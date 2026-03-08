# big_o_advisor.py
# Heuristic + optional empirical validation (via big_o) for choosing data structures / algorithms.
# Python 3.10+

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
    n: int
    operations: Dict[str, float]
    order_required: bool = False
    uniqueness_required: bool = False
    range_queries: bool = False
    updates_heavy: bool = False
    streaming: bool = False
    duplicates_expected: bool = True
    memory_sensitive: bool = False
    need_stable_sort: bool = False
    graph: Optional[Dict[str, Any]] = None

@dataclass
class Recommendation:
    data_structure: str
    algorithms: List[str]
    rationale: str
    theoretical_costs: Dict[str, str]
    notes: List[str]

@dataclass
class BigOValidation:
    """Holds the results of an optional big_o validation run."""
    ok: bool
    results: Dict[str, Dict[str, Any]]  # name -> {"best": str, "details": List[Tuple[str, float]], "timing_hint": Optional[str]}
    message: str = ""

# -----------------------------
# Canonical Big-O knowledge base (stdlib)
# -----------------------------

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
    # Data structures from prospect_nocollections.py
    "SimpleQueue": {
        "enqueue": "O(1) amortized",
        "dequeue": "O(1) amortized",
        "empty": "O(1)",
        "iteration": "O(n)",
    },
    "SinglyList": {
        "push_front": "O(1)",
        "find": "O(n)",
        "delete": "O(n)",
        "iteration": "O(n)",
    },
    "SparseVec": {
        "set": "O(1) avg",
        "get": "O(1) avg",
        "iteration_nonzero": "O(k) where k=nonzero elements",
    },
    "Stack": {
        "push": "O(1)",
        "pop": "O(1)",
        "top": "O(1)",
        "empty": "O(1)",
    },
    "Queue": {
        "enqueue": "O(1) amortized",
        "dequeue": "O(1) amortized",
        "empty": "O(1)",
    },
    "TwoStackQueue": {
        "enqueue": "O(1)",
        "dequeue": "O(1) amortized",
        "empty": "O(1)",
    },
    "HashTable": {
        "put": "O(1) avg",
        "get": "O(1) avg",
        "remove": "O(1) avg",
        "iteration": "O(n)",
    },
    "BST": {
        "insert": "O(h) avg O(log n), worst O(n)",
        "search": "O(h) avg O(log n), worst O(n)",
        "delete": "O(h) avg O(log n), worst O(n)",
        "traversal": "O(n)",
    },
    "AVL": {
        "insert": "O(log n)",
        "search": "O(log n)",
        "delete": "O(log n)",
        "rotation": "O(1)",
        "traversal": "O(n)",
    },
    "DSU": {
        "find": "O(α(n)) amortized",
        "union": "O(α(n)) amortized",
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
    notes: List[str] = []
    w_search = _weight(spec, "search", "membership")
    w_updates = _weight(spec, "insert", "delete")
    w_index = _weight(spec, "index_access")
    w_iter = _weight(spec, "iteration")
    w_range = _weight(spec, "range_query", "predecessor", "successor")
    w_topk = _weight(spec, "top_k")
    w_queue = _weight(spec, "enqueue", "dequeue")
    w_stack = _weight(spec, "push", "pop")
    w_union = _weight(spec, "union", "find")

    # Priority: Union-Find operations (only if explicit)
    if w_union > 0 and all(op not in spec.operations for op in ["push", "pop", "enqueue", "dequeue", "push_front", "sort", "sparse_access", "sparse_set"]):
        notes.append("Union-Find operations: DSU provides near-constant amortized time.")
        return ("DSU", COST_TABLE["DSU"], notes)

    # Priority: Queue operations
    if w_queue > max(w_search, w_updates, w_index, w_iter, w_stack):
        if spec.memory_sensitive:
            notes.append("Queue operations with memory constraints: TwoStackQueue provides amortized O(1) with two stacks.")
            return ("TwoStackQueue", COST_TABLE["TwoStackQueue"], notes)
        else:
            notes.append("Queue operations: SimpleQueue provides amortized O(1) enqueue/dequeue.")
            return ("Queue", COST_TABLE["Queue"], notes)

    # Priority: Stack operations
    if w_stack > max(w_search, w_updates, w_index, w_iter, w_queue):
        notes.append("Stack operations: Stack provides O(1) push/pop.")
        return ("Stack", COST_TABLE["Stack"], notes)

    # Priority: Sparse vector operations
    if spec.operations.get("sparse_access", 0) > 0 or spec.operations.get("sparse_set", 0) > 0:
        notes.append("Sparse vector operations: SparseVec provides O(1) average access for sparse data.")
        return ("SparseVec", COST_TABLE["SparseVec"], notes)

    # Priority: Linked list operations
    if spec.operations.get("push_front", 0) > max(w_search, w_updates) and w_index == 0:
        notes.append("Frequent front insertions: SinglyList provides O(1) push_front.")
        return ("SinglyList", COST_TABLE["SinglyList"], notes)

    if spec.order_required or spec.range_queries or w_range > 0:
        if spec.updates_heavy and spec.n > 5000:
            notes.append("Order & many updates: Consider AVL for balanced tree operations.")
            return ("AVL", COST_TABLE["AVL"], notes)
        notes.append("Order/range requirements: AVL provides O(log n) operations.")
        return ("AVL", COST_TABLE["AVL"], notes)

    if _dominates(w_search, w_updates) or w_search > w_iter:
        if spec.uniqueness_required and not spec.duplicates_expected:
            notes.append("Uniqueness + membership: HashTable provides O(1) average operations.")
            return ("HashTable", COST_TABLE["HashTable"], notes)
        return ("HashTable", COST_TABLE["HashTable"], notes)

    if "get_item" in spec.operations or "set_item" in spec.operations:
        return ("HashTable", COST_TABLE["HashTable"], notes)

    if w_topk > 0 or (spec.streaming and (spec.operations.get("min", 0) > 0 or spec.operations.get("max", 0) > 0)):
        notes.append("Top-k / streaming extrema: use a heap.")
        return ("heap", COST_TABLE["heap"], notes)

    if spec.operations.get("queue_ops", 0) > 0 or spec.operations.get("stack_ops", 0) > 0:
        notes.append("Queue/Stack patterns: 'deque' provides O(1) appends/pops on both ends.")
        return ("deque", COST_TABLE["deque"], notes)

    if w_index > max(w_search, w_updates, w_iter):
        return ("list", COST_TABLE["list"], notes)

    return ("list", COST_TABLE["list"], notes)


def recommend_algorithms(spec: ProblemSpec, ds_name: str) -> List[str]:
    algos: List[str] = []

    # Sorting needs
    if spec.operations.get("sort", 0) > 0 or (spec.order_required and ds_name in {"list"}):
        if spec.need_stable_sort:
            algos.append("Timsort via list.sort()  # stable, O(n log n)")
        else:
            algos.append("Timsort via list.sort()  # O(n log n)")
        
        # Add specific sorting algorithms from prospect_nocollections.py
        algos.extend([
            "insertion_sort  # O(n^2) worst, O(n) best for nearly sorted",
            "selection_sort  # O(n^2) simple",
            "bubble_sort  # O(n^2) with early termination",
            "merge_sort  # O(n log n) stable, requires O(n) extra space",
            "quick_sort  # O(n log n) average, O(n^2) worst",
            "heap_sort  # O(n log n) in-place",
            "counting_sort  # O(n+k) for integer ranges"
        ])

    # Searching
    if _weight(spec, "search", "membership") > 0:
        if ds_name in {"HashTable", "set", "dict"}:
            algos.append("Hash-based lookup  # avg O(1)")
        elif ds_name in {"AVL", "BST", "sorted_list_with_bisect"}:
            algos.append("Binary search  # O(log n)")
            algos.append("Interpolation search  # O(log log n) for uniform data")
        else:
            algos.append("Linear search  # O(n)")

    # Tree traversals
    if ds_name in {"BST", "AVL"} or spec.operations.get("traversal", 0) > 0:
        algos.extend([
            "preorder traversal  # O(n)",
            "inorder traversal  # O(n), yields sorted order for BST",
            "postorder traversal  # O(n)",
            "level_order traversal  # O(n) using queue"
        ])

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

    # Graph algorithms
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
            algos.append("DFS for reachability/connected components  # O(V+E)")
            algos.append("BFS for reachability/connected components  # O(V+E)")
        
        # MST algorithms
        if g.get("mst"):
            algos.append("Kruskal's MST with DSU  # O(E log E)")
            algos.append("Prim's MST with priority queue  # O(E log V)")
        
        if g.get("dense"):
            algos.append("For dense graphs, consider adjacency matrix + O(V^2) algorithms")

    # Mathematical algorithms
    if spec.operations.get("factorial", 0) > 0:
        algos.append("Recursive factorial  # O(n)")
    
    if spec.operations.get("fibonacci", 0) > 0:
        algos.append("Fibonacci with memoization  # O(n)")
    
    if spec.operations.get("permutations", 0) > 0:
        algos.append("Backtracking for permutations  # O(n!)")
    
    if spec.operations.get("subsets", 0) > 0:
        algos.append("Backtracking for subsets  # O(2^n)")
    
    if spec.operations.get("n_queens", 0) > 0:
        algos.append("Backtracking for N-Queens  # O(N!)")
    
    # Number theory
    if spec.operations.get("gcd", 0) > 0 or spec.operations.get("lcm", 0) > 0:
        algos.append("Euclidean algorithm for GCD  # O(log min(a,b))")
    
    if spec.operations.get("prime_factors", 0) > 0:
        algos.append("Trial division for prime factors  # O(sqrt(n))")
    
    if spec.operations.get("sieve", 0) > 0:
        algos.append("Sieve of Eratosthenes  # O(n log log n)")
    
    # Numerical integration
    if spec.operations.get("integration", 0) > 0:
        algos.append("Trapezoidal rule  # O(n) for n intervals")

    # Decision tree algorithms
    if spec.operations.get("entropy", 0) > 0:
        algos.append("Information entropy calculation  # O(n)")
    
    if spec.operations.get("decision_tree", 0) > 0:
        algos.append("ID3-style decision tree building  # O(n * features * log n)")

    return algos

# -----------------------------
# Reference implementations
# -----------------------------


def quickselect(arr: List[Any], k: int) -> Any:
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
    results: Dict[str, List[Tuple[int, float]]] = {name: [] for name in candidates}
    for n in n_values:
        data = data_factory(n)
        for name, fn in candidates.items():
            def run():
                payload = list(data)
                return fn(payload)
            median, _ = timeit_repeat(run, repeat=repeat)
            results[name].append((n, median))
    return results


def estimate_big_o(ns: List[int], times: List[float]) -> str:
    if len(ns) != len(times) or len(ns) < 3:
        return "undetermined"

    models = {
        "O(1)": lambda n: 1.0,
        "O(log n)": lambda n: math.log(max(n, 2)),
        "O(n)": lambda n: float(n),
        "O(n log n)": lambda n: n * math.log(max(n, 2)),
        "O(n^2)": lambda n: float(n) ** 2,
    }

    tmin = min(times)
    if tmin <= 0:
        shift = abs(tmin) + 1e-9
        times = [t + shift for t in times]

    scores = {}
    for name, f in models.items():
        xs = [f(n) for n in ns]
        denom = sum(x*x for x in xs) or 1e-12
        a = sum(x*y for x, y in zip(xs, times)) / denom
        preds = [a*x for x in xs]
        mse = sum((y - yhat) ** 2 for y, yhat in zip(times, preds)) / len(times)
        scores[name] = mse

    return min(scores, key=scores.get)

# -----------------------------
# big_o integration (optional)
# -----------------------------


def validate_candidates_with_big_o(
    candidates: Dict[str, Callable[[List[Any]], Any]],
    data_generator: Callable[[int], Any],
    *,
    n_measures: int = 12,
    n_repeats: int = 8,
    min_n: int = 1_000,
    max_n: int = 6_000
) -> BigOValidation:
    """
    Use the external 'big_o' package (if installed) to empirically fit complexity classes
    for each candidate. Returns BigOValidation.
    - candidates: mapping name -> function that accepts the generator's output
    - data_generator(n): must produce input of size n (CRITICAL)
    """
    try:
        import big_o  # type: ignore
    except Exception as e:
        return BigOValidation(
            ok=False,
            results={},
            message=(
                "big_o is not installed or failed to import: " + str(e) +
                ". Install with `pip install big-O` and retry."
            ),
        )

    out: Dict[str, Dict[str, Any]] = {}
    for name, fn in candidates.items():
        best, others = big_o.big_o(
            fn,
            data_generator,
            n_measures=n_measures,
            n_repeats=n_repeats,
            min_n=min_n,
            max_n=max_n,
        )
        # best is a class object with a nice __str__ representation
        # Bigovalidation parameters
        print(f"min_n: {min_n}")
        print(f"max_n: {max_n}")
        print(f"n_measures: {n_measures}")
        print(f"n_repeats: {n_repeats}")
        print(f"function: {fn}")
        details = []
        try:
            # others: mapping class_ -> residuals
            for klass, residuals in others.items():
                details.append((str(klass), float(residuals)))
            details.sort(key=lambda x: x[1])
        except Exception:
            pass
        out[name] = {
            "best": str(best),
            "details": details,
            "timing_hint": None,
        }
    return BigOValidation(ok=True, results=out, message="OK")


# -----------------------------
# Auto-candidate construction for common patterns
# -----------------------------


def auto_candidates_for_spec(spec: ProblemSpec) -> Tuple[Dict[str, Callable[[List[Any]], Any]], Callable[[int], Any]]:
    """
    Build a small candidate set + generator for common patterns detected in the spec.
    Returns (candidates, generator). If no pattern matched, returns generic iteration baseline.
    """
    # Top-k analytics
    if spec.operations.get("top_k", 0) > 0:
        K = 100  # fixed to keep model n log k distinct from n log n
        def topk_heap(xs):
            return heapq.nlargest(K, xs)
        def topk_sort(xs):
            ys = sorted(xs, reverse=True)
            return ys[:K]
        def topk_qs(xs):
            arr = list(xs)
            kth = len(arr) - K
            quickselect(arr, kth)
            top = [x for x in arr if x >= arr[kth]]
            top.sort(reverse=True)
            return top[:K]
        candidates = {
            "heapq.nlargest(k=100)": topk_heap,
            "sort_then_slice(k=100)": topk_sort,
            "quickselect_then_slice(k=100)": topk_qs,
        }
        def gen(n):
            return [random.randint(0, 10_000_000) for _ in range(n)]
        return candidates, gen

    # Membership-heavy
    if _weight(spec, "membership", "search") > _weight(spec, "insert", "delete"):
        def memb_list(xs):
            queries = [random.randint(-10**7, 10**7) for _ in range(len(xs))]
            return sum(1 for q in queries if q in xs)
        def memb_set(xs):
            s = set(xs)
            queries = [random.randint(-10**7, 10**7) for _ in range(len(xs))]
            return sum(1 for q in queries if q in s)
        candidates = {
            "list_membership": memb_list,
            "set_membership": memb_set,
        }
        def gen(n):
            return list(range(n))  # distinct ints
        return candidates, gen

    # Range queries: compare bisect bounds vs linear filter for count
    if spec.range_queries or spec.order_required or _weight(spec, "range_query") > 0:
        def count_range_bisect(xs):
            # xs must be sorted
            a, b = 2500, 7500
            lo = bisect.bisect_left(xs, a)
            hi = bisect.bisect_right(xs, b)
            return hi - lo
        def count_range_linear(xs):
            a, b = 2500, 7500
            return sum(1 for x in xs if a <= x <= b)
        candidates = {
            "bisect_range_count": count_range_bisect,
            "linear_scan_range_count": count_range_linear,
        }
        def gen(n):
            xs = [random.randint(0, 10_000) for _ in range(n)]
            xs.sort()
            return xs
        return candidates, gen

    # Fallback: simple iteration vs no-op
    def just_iter(xs):
        s = 0
        for x in xs:
            s += (x & 1)
        return s
    def noop(xs):
        return 0
    candidates = {"iterate": just_iter, "noop": noop}
    def gen(n):
        return [random.randint(0, 1000) for _ in range(n)]
    return candidates, gen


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

    theoretical = {}
    # Include all relevant operations from the chosen data structure
    for op_key, cost_val in costs.items():
        theoretical[op_key] = cost_val
    
    # Also include common operation mappings for backward compatibility
    common_mappings = {
        "membership": ["membership"],
        "insert": ["insert", "put", "push", "enqueue", "push_front"],
        "delete": ["delete", "remove", "pop", "dequeue"],
        "search": ["search", "find", "get"],
        "index_access": ["index_access"],
        "range_query": ["range_query"],
        "sort": ["sort"],
        "nlargest/nsmallest(k)": ["nlargest/nsmallest(k)"]
    }
    
    for common_op, variants in common_mappings.items():
        for variant in variants:
            if variant in costs and common_op not in theoretical:
                theoretical[common_op] = costs[variant]

    return Recommendation(
        data_structure=ds_name,
        algorithms=algos,
        rationale=rationale,
        theoretical_costs=theoretical,
        notes=notes,
    )


def recommend_and_validate(
    spec: ProblemSpec,
    *,
    use_big_o: bool = True,
    n_measures: int = 12,
    n_repeats: int = 8,
    min_n: int = 1_000,
    max_n: int = 200_000,
) -> Tuple[Recommendation, Optional[BigOValidation]]:
    """
    Produce a heuristic recommendation and, if requested and possible, run big_o validation
    on auto-constructed candidates for the spec.
    """
    rec = recommend(spec)
    if not use_big_o:
        return rec, None

    cands, gen = auto_candidates_for_spec(spec)
    validation = validate_candidates_with_big_o(
        cands,
        gen,
        n_measures=n_measures,
        n_repeats=n_repeats,
        min_n=min_n,
        max_n=max_n,
    )
    return rec, validation


# -----------------------------
# Demonstration
# -----------------------------

if __name__ == "__main__":
    # Example: top-k workload with big_o validation
    spec_topk = ProblemSpec(
        n=1_000_000,
        operations={"top_k": 5.0}
    )
    rec, val = recommend_and_validate(spec_topk, use_big_o=True, n_measures=8, n_repeats=6, min_n=5_000, max_n=150_000)
    print("=== Recommendation ===")
    print(rec)
    print("\n=== big_o validation (if available) ===")
    if val and val.ok:
        for name, info in val.results.items():
            print(f"{name}: {info['best']}")
            for klass, res in info.get("details", [])[:4]:
                print(f"    {klass:<28} residual={res:.3g}")
    elif val:
        print("Validation unavailable:", val.message)

    # Example: membership-heavy
    spec_mem = ProblemSpec(
        n=200_000,
        operations={"membership": 10.0, "insert": 1.0}
    )
    rec2, val2 = recommend_and_validate(spec_mem, use_big_o=True, n_measures=8, n_repeats=6, min_n=2_000, max_n=100_000)
    print("\n=== Recommendation (membership) ===")
    print(rec2)
    print("\n=== big_o validation (membership) ===")
    if val2 and val2.ok:
        for name, info in val2.results.items():
            print(f"{name}: {info['best']}")
            for klass, res in info.get("details", [])[:4]:
                print(f"    {klass:<28} residual={res:.3g}")
    elif val2:
        print("Validation unavailable:", val2.message)



    # Example: Top-k analytics workload
    spec = ProblemSpec(
        n=1_000_000,
        operations={"top_k": 5.0}
    )

    rec, val = recommend_and_validate(
        spec,
        use_big_o=True,    # turn on empirical validation
        n_measures=8,      # how many input sizes to test
        n_repeats=6,       # repeats per size
        min_n=1_000,
        max_n=50_000
    )

    print("Data structure:", rec.data_structure)
    print("Algorithms:", rec.algorithms)
    print("Rationale:", rec.rationale)
    print("Theoretical costs:", rec.theoretical_costs)
    print("Notes:", rec.notes)

    # Empirical results via big_o (if installed)
    if val and val.ok:
        for name, info in val.results.items():
            print(name, "=>", info["best"])
            for klass, resid in info["details"][:4]:
                print(f"  {klass:<26} residual={resid:.3g}")
    else:
        print("Validation unavailable:", val.message if val else "disabled")

