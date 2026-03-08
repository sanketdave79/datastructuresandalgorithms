
"""
prospect_nocollections.py — Same educational implementations as prospect.py
but intentionally **avoids the Python 'collections' library** (no deque,
Counter, or defaultdict). Simpler hand-rolled structures are used instead.

Each function/class includes brief Time/Space complexity notes.
"""

import heapq
import random
from math import log2

# ------------------------------------------------------------
# Utilities
# ------------------------------------------------------------

def visit(x):
    """No-op visitor used by traversals.
    Time: O(1) | Space: O(1)
    """
    pass

# A minimal FIFO queue without collections.deque
class SimpleQueue:
    """Simple list-based queue with head index.
    enqueue: O(1) amortized, dequeue: O(1) amortized, Space: O(n)
    """
    def __init__(self):
        self._data = []
        self._head = 0
    def enqueue(self, x):
        self._data.append(x)
    def dequeue(self):
        if self._head >= len(self._data):
            return None
        x = self._data[self._head]
        self._head += 1
        # compact occasionally
        if self._head > 64 and self._head * 2 > len(self._data):
            self._data = self._data[self._head:]
            self._head = 0
        return x
    def empty(self):
        return self._head >= len(self._data)

# ------------------------------------------------------------
# SECTION 2 — Getting Started
# ------------------------------------------------------------

def example_quadratic(a):
    """O(n^2) nested loops."""
    n = len(a)
    for i in range(n):
        for j in range(n):
            _ = a[i], a[j]


class LCG:
    """Linear Congruential Generator.
    next(): O(1) time/space
    """
    def __init__(self, seed, a=1664525, c=1013904223, m=2**32):
        self.x = seed; self.a=a; self.c=c; self.m=m
    def next(self):
        self.x = (self.a*self.x + self.c) % self.m
        return self.x


def rand_int(lo, hi):
    return random.randint(lo, hi)


def shuffle(a):
    """Fisher–Yates shuffle. Time O(n), Space O(1)."""
    for i in range(len(a)-1, 0, -1):
        j = rand_int(0, i)
        a[i], a[j] = a[j], a[i]


def gcd(a, b):
    while b:
        a, b = b, a % b
    return abs(a)

def lcm(a, b):
    return abs(a*b) // gcd(a, b) if a and b else 0


def prime_factors(n):
    f = []
    d = 2
    while d*d <= n:
        while n % d == 0:
            f.append(d); n //= d
        d += 1 if d == 2 else 2
    if n > 1: f.append(n)
    return f


def sieve(n):
    is_prime = [True]*(n+1)
    if n >= 0: is_prime[0] = False
    if n >= 1: is_prime[1] = False
    p = 2
    while p*p <= n:
        if is_prime[p]:
            for q in range(p*p, n+1, p):
                is_prime[q] = False
        p += 1
    return [i for i in range(n+1) if is_prime[i]]


def is_prime_simple(n):
    if n < 2: return False
    i = 2
    while i*i <= n:
        if n % i == 0: return False
        i += 1
    return True


def trapz(f, a, b, n=1000):
    h = (b-a)/n
    s = 0.5*(f(a) + f(b))
    for k in range(1, n):
        s += f(a + k*h)
    return s*h


# Singly Linked List
class Node:
    def __init__(self, v, nxt=None):
        self.v = v
        self.nxt = nxt


class SinglyList:
    def __init__(self):
        self.head = None
    def push_front(self, v):
        self.head = Node(v, self.head)
    def find(self, key):
        cur = self.head
        while cur:
            if cur.v == key: return cur
            cur = cur.nxt
        return None
    def delete(self, key):
        cur, prev = self.head, None
        while cur:
            if cur.v == key:
                if prev: prev.nxt = cur.nxt
                else: self.head = cur.nxt
                return True
            prev, cur = cur, cur.nxt
        return False

def sorted_insert(head, v):
    if not head or v <= head.v:
        return Node(v, head)
    cur = head
    while cur.nxt and cur.nxt.v < v:
        cur = cur.nxt
    cur.nxt = Node(v, cur.nxt)
    return head


def merge_sort_list(head):
    if not head or not head.nxt: return head
    slow, fast = head, head.nxt
    while fast and fast.nxt:
        slow, fast = slow.nxt, fast.nxt.nxt
    mid = slow.nxt; slow.nxt = None
    a = merge_sort_list(head)
    b = merge_sort_list(mid)
    dummy = Node(0); t = dummy
    while a and b:
        if a.v <= b.v:
            t.nxt, a = a, a.nxt
        else:
            t.nxt, b = b, b.nxt
        t = t.nxt
    t.nxt = a or b
    return dummy.nxt

# ------------------------------------------------------------
# SECTION 3 — Arrays
# ------------------------------------------------------------

def insert_at(a, i, x):
    a.append(None)
    for k in range(len(a)-1, i, -1):
        a[k] = a[k-1]
    a[i] = x

def delete_at(a, i):
    for k in range(i, len(a)-1):
        a[k] = a[k+1]
    a.pop()

def idx_lower(i, j):
    if i < j: raise ValueError('i must be >= j for lower triangular index')
    return i*(i+1)//2 + j

class SparseVec:
    def __init__(self):
        self.map = {}
    def set(self, i, v):
        if v == 0:
            if i in self.map: del self.map[i]
        else:
            self.map[i] = v
    def get(self, i):
        return self.map[i] if i in self.map else 0

# ------------------------------------------------------------
# SECTION 4 — Stacks & Queues
# ------------------------------------------------------------

class Stack:
    def __init__(self): self.a = []
    def push(self, x): self.a.append(x)
    def pop(self): return self.a.pop() if self.a else None
    def top(self): return self.a[-1] if self.a else None
    def empty(self): return len(self.a) == 0

class Queue:
    """Simple queue built on SimpleQueue for API parity with earlier code."""
    def __init__(self): self.q = SimpleQueue()
    def enqueue(self, x): self.q.enqueue(x)
    def dequeue(self): return self.q.dequeue()
    def empty(self): return self.q.empty()

class TwoStackQueue:
    def __init__(self): self.in_s, self.out_s = [], []
    def enqueue(self, x): self.in_s.append(x)
    def dequeue(self):
        if not self.out_s:
            while self.in_s: self.out_s.append(self.in_s.pop())
        return self.out_s.pop() if self.out_s else None

# ------------------------------------------------------------
# SECTION 5 — Sorting
# ------------------------------------------------------------

def insertion_sort(a):
    for i in range(1, len(a)):
        x, j = a[i], i-1
        while j >= 0 and a[j] > x:
            a[j+1] = a[j]; j -= 1
        a[j+1] = x

def selection_sort(a):
    n = len(a)
    for i in range(n):
        m = i
        for j in range(i+1, n):
            if a[j] < a[m]: m = j
        a[i], a[m] = a[m], a[i]

def bubble_sort(a):
    n = len(a)
    for i in range(n-1):
        swapped = False
        for j in range(n-1-i):
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]; swapped = True
        if not swapped: break

def merge_sort(a):
    if len(a) <= 1: return a[:]
    mid = len(a)//2
    L = merge_sort(a[:mid]); R = merge_sort(a[mid:])
    i = j = 0; out = []
    while i < len(L) and j < len(R):
        if L[i] <= R[j]: out.append(L[i]); i += 1
        else: out.append(R[j]); j += 1
    out.extend(L[i:]); out.extend(R[j:])
    return out

def _partition(a, lo, hi):
    p = a[hi]; i = lo
    for j in range(lo, hi):
        if a[j] <= p:
            a[i], a[j] = a[j], a[i]; i += 1
    a[i], a[hi] = a[hi], a[i]
    return i

def quick_sort(a, lo=0, hi=None):
    if hi is None: hi = len(a)-1
    if lo < hi:
        p = _partition(a, lo, hi)
        quick_sort(a, lo, p-1)
        quick_sort(a, p+1, hi)

def _heapify_down(a, i, n):
    while True:
        l, r, m = 2*i+1, 2*i+2, i
        if l < n and a[l] > a[m]: m = l
        if r < n and a[r] > a[m]: m = r
        if m == i: break
        a[i], a[m] = a[m], a[i]; i = m

def heap_sort(a):
    n = len(a)
    for i in range(n//2 - 1, -1, -1):
        _heapify_down(a, i, n)
    for end in range(n-1, 0, -1):
        a[0], a[end] = a[end], a[0]
        _heapify_down(a, 0, end)

def counting_sort(a, k):
    cnt = [0]*(k+1)
    for x in a: cnt[x] += 1
    out = []
    for v in range(k+1):
        out.extend([v]*cnt[v])
    return out

# ------------------------------------------------------------
# SECTION 6 — Searching
# ------------------------------------------------------------

def linear_search(a, key):
    for i, v in enumerate(a):
        if v == key: return i
    return -1

def binary_search(a, key):
    lo, hi = 0, len(a)-1
    while lo <= hi:
        mid = (lo+hi)//2
        if a[mid] == key: return mid
        if a[mid] < key: lo = mid + 1
        else: hi = mid - 1
    return -1

def interpolation_search(a, key):
    lo, hi = 0, len(a)-1
    while lo <= hi and a[lo] <= key <= a[hi]:
        if a[hi] == a[lo]:
            return lo if a[lo] == key else -1
        pos = lo + (key - a[lo]) * (hi - lo) // (a[hi] - a[lo])
        if a[pos] == key: return pos
        if a[pos] < key: lo = pos + 1
        else: hi = pos - 1
    return -1

# ------------------------------------------------------------
# SECTION 7 — Hash Tables (Chaining)
# ------------------------------------------------------------

class HashTable:
    def __init__(self, cap=16):
        self.buckets = [[] for _ in range(cap)]
    def _idx(self, key):
        return hash(key) % len(self.buckets)
    def put(self, key, val):
        b = self.buckets[self._idx(key)]
        for i in range(len(b)):
            if b[i][0] == key:
                b[i] = (key, val); return
        b.append((key, val))
    def get(self, key, default=None):
        b = self.buckets[self._idx(key)]
        for k, v in b:
            if k == key: return v
        return default
    def remove(self, key):
        b = self.buckets[self._idx(key)]
        for i in range(len(b)):
            if b[i][0] == key:
                b.pop(i); return True
        return False

# ------------------------------------------------------------
# SECTION 8 — Recursion
# ------------------------------------------------------------

def factorial(n):
    if n <= 1: return 1
    return n * factorial(n-1)

def fib_memo(n, memo=None):
    if memo is None: memo = {}
    if n <= 1: return n
    if n in memo: return memo[n]
    memo[n] = fib_memo(n-1, memo) + fib_memo(n-2, memo)
    return memo[n]

# ------------------------------------------------------------
# SECTION 9 — Backtracking
# ------------------------------------------------------------

def permutations(nums):
    used = [False]*len(nums); cur=[]; out=[]
    def dfs():
        if len(cur) == len(nums):
            out.append(cur.copy()); return
        for i in range(len(nums)):
            if not used[i]:
                used[i] = True; cur.append(nums[i])
                dfs()
                cur.pop(); used[i] = False
    dfs(); return out

def subsets(nums):
    out=[]
    def dfs(i, path):
        if i == len(nums):
            out.append(path.copy()); return
        dfs(i+1, path)
        path.append(nums[i]); dfs(i+1, path); path.pop()
    dfs(0, []); return out

def n_queens(n):
    cols=set(); diag=set(); adiag=set(); out=[]; board=[["."]*n for _ in range(n)]
    def dfs(r):
        if r == n:
            out.append(["".join(row) for row in board]); return
        for c in range(n):
            if c in cols or (r-c) in diag or (r+c) in adiag: continue
            cols.add(c); diag.add(r-c); adiag.add(r+c); board[r][c]="Q"
            dfs(r+1)
            board[r][c]="."; cols.remove(c); diag.remove(r-c); adiag.remove(r+c)
    dfs(0); return out

# ------------------------------------------------------------
# SECTION 10 — Trees
# ------------------------------------------------------------

class TNode:
    def __init__(self, v, L=None, R=None):
        self.v=v; self.L=L; self.R=R

def preorder(root):
    if not root: return
    visit(root.v); preorder(root.L); preorder(root.R)

def inorder(root):
    if not root: return
    inorder(root.L); visit(root.v); inorder(root.R)

def postorder(root):
    if not root: return
    postorder(root.L); postorder(root.R); visit(root.v)

def level_order(root):
    if not root: return
    q = SimpleQueue(); q.enqueue(root)
    while not q.empty():
        node = q.dequeue(); visit(node.v)
        if node.L: q.enqueue(node.L)
        if node.R: q.enqueue(node.R)

def bst_insert(root, x):
    if not root: return TNode(x)
    if x < root.v: root.L = bst_insert(root.L, x)
    elif x > root.v: root.R = bst_insert(root.R, x)
    return root

def bst_search(root, x):
    while root and root.v != x:
        root = root.L if x < root.v else root.R
    return root

def bst_delete(root, x):
    if not root: return None
    if x < root.v: root.L = bst_delete(root.L, x)
    elif x > root.v: root.R = bst_delete(root.R, x)
    else:
        if not root.L: return root.R
        if not root.R: return root.L
        s = root.R
        while s.L: s = s.L
        root.v = s.v
        root.R = bst_delete(root.R, s.v)
    return root

# ------------------------------------------------------------
# SECTION 11 — AVL Tree
# ------------------------------------------------------------

class AVL:
    class Node:
        def __init__(self, v):
            self.v=v; self.L=None; self.R=None; self.h=1
    def height(self, n):
        return n.h if n else 0
    def rotate_right(self, y):
        x = y.L; T2 = x.R
        x.R = y; y.L = T2
        y.h = 1 + max(self.height(y.L), self.height(y.R))
        x.h = 1 + max(self.height(x.L), self.height(x.R))
        return x
    def rotate_left(self, x):
        y = x.R; T2 = y.L
        y.L = x; x.R = T2
        x.h = 1 + max(self.height(x.L), self.height(x.R))
        y.h = 1 + max(self.height(y.L), self.height(y.R))
        return y
    def balance_factor(self, n):
        return self.height(n.L) - self.height(n.R)
    def insert(self, root, key):
        if not root: return AVL.Node(key)
        if key < root.v: root.L = self.insert(root.L, key)
        elif key > root.v: root.R = self.insert(root.R, key)
        else: return root
        root.h = 1 + max(self.height(root.L), self.height(root.R))
        b = self.balance_factor(root)
        if b > 1 and key < root.L.v:   # LL
            return self.rotate_right(root)
        if b < -1 and key > root.R.v:  # RR
            return self.rotate_left(root)
        if b > 1 and key > root.L.v:   # LR
            root.L = self.rotate_left(root.L)
            return self.rotate_right(root)
        if b < -1 and key < root.R.v:  # RL
            root.R = self.rotate_right(root.R)
            return self.rotate_left(root)
        return root

# ------------------------------------------------------------
# SECTION 12 — Decision Trees (no Counter/defaultdict)
# ------------------------------------------------------------

def entropy(labels):
    # manual frequency counts
    counts = {}
    n = len(labels)
    for y in labels:
        counts[y] = counts.get(y, 0) + 1
    if n == 0: return 0.0
    total = 0.0
    for c in counts.values():
        p = c / n
        total -= p * log2(p)
    return total

def majority(labels):
    counts = {}
    for y in labels:
        counts[y] = counts.get(y, 0) + 1
    best, bestc = None, -1
    for k, c in counts.items():
        if c > bestc: best, bestc = k, c
    return best

def best_split(dataset, features):
    base = entropy([y for _, y in dataset])
    best_gain, best_feat = 0.0, None
    for f in features:
        parts = {}
        for x, y in dataset:
            key = x[f]
            if key in parts: parts[key].append((x, y))
            else: parts[key] = [(x, y)]
        n = len(dataset)
        new_ent = 0.0
        for p in parts.values():
            sub_labels = [y for _, y in p]
            new_ent += (len(p)/n) * entropy(sub_labels)
        gain = base - new_ent
        if gain > best_gain: best_gain, best_feat = gain, f
    return best_feat

class DTNode:
    def __init__(self, feat=None, pred=None):
        self.feat=feat; self.pred=pred; self.children={}

def build_tree(dataset, features):
    labels = [y for _, y in dataset]
    # stop if pure label
    first = labels[0] if labels else None
    pure = True
    for y in labels:
        if y != first:
            pure = False; break
    if pure:
        return DTNode(pred=first)
    if not features:
        return DTNode(pred=majority(labels))
    f = best_split(dataset, features)
    node = DTNode(feat=f)
    parts = {}
    for x, y in dataset:
        key = x[f]
        if key in parts: parts[key].append((x, y))
        else: parts[key] = [(x, y)]
    for val, subset in parts.items():
        node.children[val] = build_tree(subset, features - {f})
    return node

# ------------------------------------------------------------
# SECTION 13 — Graph Algorithms (no deque)
# ------------------------------------------------------------

def dfs_graph(adj, s):
    seen=set()
    def dfs(u):
        seen.add(u); visit(u)
        for v in adj.get(u, []):
            if v not in seen: dfs(v)
    dfs(s)

def bfs_graph(adj, s):
    seen={s}
    q = SimpleQueue(); q.enqueue(s)
    while not q.empty():
        u = q.dequeue(); visit(u)
        for v in adj.get(u, []):
            if v not in seen:
                seen.add(v); q.enqueue(v)

class DSU:
    def __init__(self, n):
        self.p=list(range(n)); self.r=[0]*n
    def find(self, x):
        if self.p[x]!=x: self.p[x]=self.find(self.p[x])
        return self.p[x]
    def union(self, a, b):
        a, b = self.find(a), self.find(b)
        if a==b: return False
        if self.r[a]<self.r[b]: a, b = b, a
        self.p[b]=a
        if self.r[a]==self.r[b]: self.r[a]+=1
        return True

def kruskal(n, edges):
    edges = sorted(edges)
    dsu=DSU(n); mst=[]; total=0
    for w,u,v in edges:
        if dsu.union(u,v):
            mst.append((u,v,w)); total+=w
    return mst, total

def prim(adj, start=0):
    seen=set([start])
    pq=[]
    for v,w in adj.get(start, []): heapq.heappush(pq, (w, start, v))
    mst=[]; total=0
    while pq:
        w,u,v = heapq.heappop(pq)
        if v in seen: continue
        seen.add(v); mst.append((u,v,w)); total+=w
        for x,wx in adj.get(v, []):
            if x not in seen: heapq.heappush(pq,(wx,v,x))
    return mst, total

def dijkstra(adj, s):
    INF = float('inf')
    dist = {}
    for u in adj: dist[u] = INF
    dist[s]=0
    pq=[(0, s)]
    while pq:
        d,u = heapq.heappop(pq)
        if d != dist[u]: continue
        for v,w in adj.get(u, []):
            nd = d + w
            if nd < dist.get(v, INF):
                dist[v] = nd
                heapq.heappush(pq, (nd, v))
    return dist

# ------------------------------------------------------------
# Smoke test
# ------------------------------------------------------------
if __name__ == '__main__':
    # Sorting check
    a = [5,1,4,2,8]
    insertion_sort(a)
    assert a == [1,2,4,5,8]
    # BFS/DFS check
    g = {0:[1,2], 1:[2], 2:[0,3], 3:[3]}
    bfs_graph(g, 2)
    dfs_graph(g, 2)
    print('prospect_nocollections.py: basic checks passed.')
