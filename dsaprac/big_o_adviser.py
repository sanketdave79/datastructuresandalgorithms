
# big_o_advisor.py
# A heuristic + benchmarking "Big-O advisor" to recommend data structures and algorithms
# based on operation profiles and constraints, and optionally validate via microbenchmarks.
#
# Standard library only. Python 3.10+ recommended.

from __future__ import annotations
from dataclasses import dataclass
from typing import Callable, Dict, List, Optional, Tuple, Any
import time
import statistics
import random
import bisect
import heapq
from collections import deque, defaultdict
import math

# -----------------------------
# Data models
# -----------------------------

@dataclass
class ProblemSpec:
    """
    Describe your problem in terms of operations and constraints.

    operations: weights or relative frequencies in [0, 1] (they don't have to sum to 1,
                but relative magnitudes matter).
        Supported ops (you can add more):
          - 'insert', 'delete', 'search', 'membership', 'iteration',
            'min', 'max', 'top_k', 'range_query', 'predecessor', 'successor', 'index_access'

    n: expected number of elements
    constraints: flags to drive heuristics
    """
    n: int
    operations: Dict[str, float]
    order_required: bool = False
    uniqueness_required: bool = False
    range_queries: bool = False        # e.g., count/range sum or value range lookups
    updates_heavy: bool = False        # many inserts/deletes relative to reads
    streaming: bool = False            # input streaming; one-pass preferred
    duplicates_expected: bool = True
    memory_sensitive: bool = False
    need_stable_sort: bool = False
    graph: Optional[Dict[str, Any]] = None  # e.g., {'weighted': True, 'negative_edges': False, 'dense': False, 'shortest_path': True}

@dataclass
class Recommendation:
    data_structure: str
    algorithms: List[str]
    rationale: str
    theoretical_costs: Dict[str, str]  # op -> Big-O string
    notes: List[str]

# -----------------------------
# Canonical Big-O knowledge base (Python stdlib)
# -----------------------------

# Typical (amortized/average) complexities in CPython for core containers.
# Note: worst-cases can degrade; these are practical averages for typical workloads.
COST_TABLE: Dict[str, Dict[str, str]] = {
    "list": {
        "insert_end": "O(1) amortized",
        "insert_front": "O(n)",
        "delete_by_value": "O(n)",
        "delete_end": "O(1)",
        "search_linear": "O(n)",
        "index_access": "O(1)",
        "iteration": "O(n)",
        "sort": "O(n log n)",
    },
    "deque": {
        "append_left/right": "O(1)",
        "pop_left/right": "O(1)",
        "search_linear": "O(n)",
        "iteration": "O(n)",
    },
    "set": {
        "insert": "O(1) avg",
        "delete": "O(1) avg",
        "membership": "O(1) avg",
        "iteration": "O(n)",
    },
    "dict": {
        "set_item": "O(1) avg",
        "get_item": "O(1) avg",
        "delete": "O(1) avg",
        "iteration": "O(n)",
    },
    "heap": {
        "push": "O(log n)",
        "pop": "O(log n)",
        "peek_min": "O(1)",
        "build_heap": "O(n)",
        "nlargest/nsmallest(k)": "O(n log k)",
    },
    "sorted_list_with_bisect": {
        "membership": "O(log n) + O(1) compare",
        "insert": "O(n) (shift)",
        "delete": "O(n) (shift)",
        "range_query": "O(log n + k) (two bisects + output size)",
        "predecessor/successor": "O(log n)",
        "iteration_sorted": "O(n)",
    },
}

# -----------------------------
# Heuristic rules
# -----------------------------

def _weight(spec: ProblemSpec, *ops: str) -> float:
    return sum(spec.operations.get(op, 0.0) for op in ops)

def _dominates(a: float, b: float, factor: float = 2.0) -> bool:
    return a >= factor * b

def recommend_data_structure(spec: ProblemSpec) -> Tuple[str, Dict[str, str], List[str]]:
    """
    Heuristic recommendation of a primary data structure based on the ProblemSpec.
    Returns (ds_name, op_costs, notes).
    """
    notes: List[str] = []
    w_search = _weight(spec, "search", "membership")
    w_updates = _weight(spec, "insert", "delete")
    w_index = _weight(spec, "index_access")
    w_iter = _weight(spec, "iteration")
    w_range = _weight(spec, "range_query", "predecessor", "successor")
    w_topk = _weight(spec, "top_k")

    # 1) Order / range requirements
    if spec.order_required or spec.range_queries or w_range > 0:
        # If updates are heavy, Python stdlib lacks a balanced tree.
        # We choose "sorted list + bisect" if updates are light to moderate.
        if spec.updates_heavy and spec.n > 5000:
            notes.append("Order & many updates: Python stdlib lacks balanced tree; consider third-party (e.g., 'sortedcontainers') or redesign.")
        return ("sorted_list_with_bisect", COST_TABLE["sorted_list_with_bisect"], notes)

    # 2) Membership-dominant workloads (e.g., de-duplication, existence checks)
    if _dominates(w_search, w_updates) or w_search > w_iter:
        if spec.uniqueness_required and not spec.duplicates_expected:
            notes.append("Uniqueness + membership: 'set' is ideal.")
        return ("set", COST_TABLE["set"], notes)

    # 3) Key-value access patterns
    if "get_item" in spec.operations or "set_item" in spec.operations:
        return ("dict", COST_TABLE["dict"], notes)

    # 4) Top-k or streaming-min/max
    if w_topk > 0 or (spec.streaming and (spec.operations.get("min", 0) > 0 or spec.operations.get("max", 0) > 0)):
        notes.append("Top-k / streaming extrema: use a heap.")
        return ("heap", COST_TABLE["heap"], notes)

    # 5) FIFO/LIFO heavy (queues/stacks)
    if spec.operations.get("queue_ops", 0) > 0 or spec.operations.get("stack_ops", 0) > 0:
        notes.append("Queue/Stack patterns: 'deque' provides O(1) appends/pops on both ends.")
        return ("deque", COST_TABLE["deque"], notes)

    # 6) Index-heavy random access
    if w_index > max(w_search, w_updates, w_iter):
        return ("list", COST_TABLE["list"], notes)

    # 7) Default: list for general iteration with modest updates
    return ("list", COST_TABLE["list"], notes)

def recommend_algorithms(spec: ProblemSpec, ds_name: str) -> List[str]:
    """
    Recommend algorithms given problem constraints and chosen DS.
    """
    algos: List[str] = []

    # Sorting needs
    if spec.operations.get("sort", 0) > 0 or (spec.order_required and ds_name in {"list"}):
        if spec.need_stable_sort:
            algos.append("Timsort via list.sort()  # stable, O(n log n)")
        else:
            algos.append("Timsort via list.sort()  # O(n log n)")

    # Searching
    if _weight(spec, "search", "membership") > 0:
        if ds_name in {"set", "dict"}:
            algos.append("Hash-based lookup  # avg O(1)")
        elif ds_name == "sorted_list_with_bisect":
            algos.append("Binary search via bisect  # O(log n)")
        else:
            algos.append("Linear scan  # O(n)")

    # Selection / Top-k
    if spec.operations.get("top_k", 0) > 0:
        algos.append("heapq.nlargest / nsmallest (k)  # O(n log k)")
        algos.append("Quickselect for k-th order statistic (average O(n)); then partition")

    # Range queries
    if spec.range_queries or _weight(spec, "range_query", "predecessor", "successor") > 0:
        if spec.updates_heavy:
            algos.append("Consider Fenwick/BIT or Segment Tree (not in stdlib); for static arrays use prefix sums")
        else:
            algos.append("Use bisect on sorted list for index bounds, then slice  # O(log n + k)")

    # Graph
    if spec.graph:
        g = spec.graph
        if g.get("shortest_path"):
            if g.get("weighted"):
                if g.get("negative_edges"):
                    algos.append("Bellman-Ford  # O(V*E)")
                else:
                    algos.append("Dijkstra with binary heap  # O(E log V)")
            else:
                algos.append("BFS for unweighted shortest paths  # O(V+E)")
        else:
            algos.append("BFS/DFS for reachability/connected components  # O(V+E)")
        if g.get("dense"):
            algos.append("For dense graphs, consider adjacency matrix + O(V^2) algorithms")

    return algos

# -----------------------------
# Reference implementations (for benchmarking & usage)
# -----------------------------

def quickselect(arr: List[Any], k: int) -> Any:
    """Average O(n) selection (k is 0-indexed)."""
    if not (0 <= k < len(arr)):
        raise IndexError("k out of range")

    def partition(a, left, right, pivot_index):
        pivot = a[pivot_index]
        a[pivot_index], a[right] = a[right], a[pivot_index]
        store = left
        for i in range(left, right):
            if a[i] < pivot:
                a[store], a[i] = a[i], a[store]
                store += 1
        a[right], a[store] = a[store], a[right]
        return store

    left, right = 0, len(arr) - 1
    while True:
        if left == right:
            return arr[left]
        pivot_index = random.randint(left, right)
        pivot_index = partition(arr, left, right, pivot_index)
        if k == pivot_index:
            return arr[k]
        elif k < pivot_index:
            right = pivot_index - 1
        else:
            left = pivot_index + 1

def bfs(adj: Dict[Any, List[Any]], src: Any) -> Dict[Any, int]:
    """Unweighted shortest paths (distance in edges) from src."""
    dist = {src: 0}
    q = deque([src])
    while q:
        u = q.popleft()
        for v in adj.get(u, []):
            if v not in dist:
                dist[v] = dist[u] + 1
                q.append(v)
    return dist

def dijkstra(adj_w: Dict[Any, List[Tuple[Any, float]]], src: Any) -> Dict[Any, float]:
    """Dijkstra for non-negative edges using a binary heap."""
    dist = defaultdict(lambda: math.inf)
    dist[src] = 0.0
    pq = [(0.0, src)]
    visited = set()
    while pq:
        d, u = heapq.heappop(pq)
        if u in visited:
            continue
        visited.add(u)
        for v, w in adj_w.get(u, []):
            nd = d + w
            if nd < dist[v]:
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dict(dist)

# -----------------------------
# Micro-benchmarking
# -----------------------------

def _time_once(fn: Callable[[], Any]) -> float:
    start = time.perf_counter()
    fn()
    return time.perf_counter() - start

def timeit_repeat(fn: Callable[[], Any], repeat: int = 5, warmup: int = 1) -> Tuple[float, float]:
    """Return (median_seconds, stdev_seconds)."""
    for _ in range(warmup):
        fn()
    samples = [_time_once(fn) for _ in range(repeat)]
    return statistics.median(samples), statistics.pstdev(samples)

def benchmark_candidates(
    candidates: Dict[str, Callable[[List[Any]], Any]],
    data_factory: Callable[[int], List[Any]],
    n_values: List[int],
    repeat: int = 5
) -> Dict[str, List[Tuple[int, float]]]:
    """
    Run each candidate on data sizes in n_values. Returns mapping:
      name -> [(n, median_time_sec), ...]
    """
    results: Dict[str, List[Tuple[int, float]]] = {name: [] for name in candidates}
    for n in n_values:
        data = data_factory(n)
        for name, fn in candidates.items():
            # Each function should accept the data (copy if destructive)
            def run():
                payload = list(data)  # shallow copy for fairness; adjust if needed
                return fn(payload)
            median, _ = timeit_repeat(run, repeat=repeat)
            results[name].append((n, median))
    return results

# Optional: crude complexity model fit among {O(1), O(log n), O(n), O(n log n), O(n^2)}
def estimate_big_o(ns: List[int], times: List[float]) -> str:
    """
    Fit timing data to a small set of growth models and pick the best by least squares on
    log-transformed space where appropriate. This is a rough estimate, not a proof.
    """
    if len(ns) != len(times) or len(ns) < 3:
        return "undetermined"

    models = {
        "O(1)": lambda n: 1.0,
        "O(log n)": lambda n: math.log(max(n, 2)),
        "O(n)": lambda n: float(n),
        "O(n log n)": lambda n: n * math.log(max(n, 2)),
        "O(n^2)": lambda n: float(n) ** 2,
    }

    # Normalize times to mitigate constant factors
    tmin = min(times)
    if tmin <= 0:
        shift = abs(tmin) + 1e-9
        times = [t + shift for t in times]

    scores = {}
    for name, f in models.items():
        xs = [f(n) for n in ns]
        # Linear fit y ≈ a*x via least squares (origin fit)
        denom = sum(x*x for x in xs) or 1e-12
        a = sum(x*y for x, y in zip(xs, times)) / denom
        preds = [a*x for x in xs]
        mse = sum((y - yhat) ** 2 for y, yhat in zip(times, preds)) / len(times)
        scores[name] = mse

    return min(scores, key=scores.get)

# -----------------------------
# High-level API
# -----------------------------

def recommend(spec: ProblemSpec) -> Recommendation:
    ds_name, costs, notes = recommend_data_structure(spec)
    algos = recommend_algorithms(spec, ds_name)

    rationale_lines = []
    w = spec.operations
    if spec.order_required or spec.range_queries:
        rationale_lines.append("Order / range queries influence DS toward sorted structures.")
    if w.get("membership", 0) > 0:
        rationale_lines.append("Membership checks favor hash-based structures (set/dict) for O(1) average time.")
    if spec.updates_heavy:
        rationale_lines.append("Frequent updates steer away from structures with O(n) shifts.")
    if spec.streaming:
        rationale_lines.append("Streaming inputs often benefit from heaps or one-pass methods.")
    if spec.memory_sensitive:
        rationale_lines.append("Memory sensitivity suggests lean structures and fewer copies.")
    if spec.graph:
        rationale_lines.append("Graph requirements added BFS/Dijkstra/Bellman-Ford candidates.")

    rationale = " ".join(rationale_lines) or "Chosen by balancing your operation mix against typical Python Big-O characteristics."

    # Flatten a few likely op costs for convenience
    theoretical = {}
    for op in ["membership", "insert", "delete", "search_linear", "index_access", "range_query", "sort", "nlargest/nsmallest(k)"]:
        for k, v in costs.items():
            if k.startswith(op):
                theoretical[op] = v

    return Recommendation(
        data_structure=ds_name,
        algorithms=algos,
        rationale=rationale,
        theoretical_costs=theoretical,
        notes=notes,
    )

# -----------------------------
# Demonstration
# -----------------------------

if __name__ == "__main__":
    # Example 1: Heavy membership checks with uniqueness
    spec1 = ProblemSpec(
        n=100_000,
        operations={"membership": 10.0, "insert": 1.0, "iteration": 1.0},
        uniqueness_required=True,
        duplicates_expected=False
    )
    rec1 = recommend(spec1)
    print("=== Example 1 ===")
    print(rec1)

    # Example 2: Range queries with light updates
    spec2 = ProblemSpec(
        n=200_000,
        operations={"range_query": 5.0, "search": 1.0, "insert": 0.2},
        order_required=True,
        updates_heavy=False
    )
    rec2 = recommend(spec2)
    print("\n=== Example 2 ===")
    print(rec2)

    # Example 3: Top-k on a stream
    spec3 = ProblemSpec(
        n=1_000_000,
        operations={"top_k": 5.0},
        streaming=True
    )
    rec3 = recommend(spec3)
    print("\n=== Example 3 ===")
    print(rec3)

    # Micro-benchmark sample: compare top-k methods
    def data_factory(n):  # random integers
        return [random.randint(0, 10_000_000) for _ in range(n)]

    def topk_heap_k100(a):
        return heapq.nlargest(100, a)

    def topk_sort_k100(a):
        a.sort(reverse=True)
        return a[:100]

    def topk_quickselect_k100(a):
        kth = quickselect(a, len(a) - 100)  # 100 largest => kth at n-100
        # partition done by quickselect; now collect
        top = [x for x in a if x >= kth]
        top.sort(reverse=True)
        return top[:100]

    candidates = {
        "heapq.nlargest(k=100)": topk_heap_k100,
        "sort_then_slice(k=100)": topk_sort_k100,
        "quickselect_then_slice(k=100)": topk_quickselect_k100,
    }
    ns = [10_000, 50_000, 100_000]
    results = benchmark_candidates(candidates, data_factory, ns, repeat=3)
    print("\n=== Benchmark (Top-k) ===")
    for name, rows in results.items():
        est = estimate_big_o([n for n, _ in rows], [t for _, t in rows])
        print(name, rows, "estimated:", est)
