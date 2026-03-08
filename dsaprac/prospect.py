
"""
prospect.py — Python-style pseudocode implementations covering topics from
"Data Structures and Algorithms: From Zero to Hero".

Each public function/class includes a docstring with **Time** and **Space**
complexity notes (worst/average where relevant). These reflect standard results
from widely cited references like Big-O Cheat Sheet and GeeksforGeeks.

References (general):
- Big-O Algorithm Complexity Cheat Sheet (bigocheatsheet.com)
- GeeksforGeeks time/space complexity references for DS & algorithms

NOTE: These are educational references; constants and low-level details may vary
by language/runtime and particular implementation choices.
"""

from collections import deque, Counter, defaultdict
import heapq
import random
from math import log2

# ------------------------------------------------------------
# Utilities
# ------------------------------------------------------------

def visit(x):
    """No-op visitor used by traversals.

    Time: O(1)
    Space: O(1)
    """
    pass

# ------------------------------------------------------------
# SECTION 2 — Getting Started: Big-O examples, numerics, randomness, linked lists
# ------------------------------------------------------------

def example_quadratic(a):
    """Illustrative nested loops.

    Time: O(n^2)
    Space: O(1)
    """
    n = len(a)
    for i in range(n):
        for j in range(n):
            _ = a[i], a[j]


class LCG:
    """Linear Congruential Generator (illustrative RNG).

    next():
      Time: O(1) | Space: O(1)
    """
    def __init__(self, seed, a=1664525, c=1013904223, m=2**32):
        self.x = seed; self.a=a; self.c=c; self.m=m
    def next(self):
        self.x = (self.a*self.x + self.c) % self.m
        return self.x


def rand_int(lo, hi):
    """Return random integer in [lo, hi].

    Delegates to Python's RNG (not analyzed here).
    """
    return random.randint(lo, hi)


def shuffle(a):
    """Fisher–Yates shuffle (in-place uniform shuffle).

    Time: O(n)
    Space: O(1)
    """
    for i in range(len(a)-1, 0, -1):
        j = rand_int(0, i)
        a[i], a[j] = a[j], a[i]


def gcd(a, b):
    """Euclid's algorithm for greatest common divisor.

    Time: O(log min(a,b))
    Space: O(1)
    """
    while b:
        a, b = b, a % b
    return abs(a)


def lcm(a, b):
    """Least common multiple using gcd.

    Time: O(log min(a,b)) via gcd
    Space: O(1)
    """
    return abs(a*b) // gcd(a, b) if a and b else 0


def prime_factors(n):
    """Trial-division prime factorization.

    Time: O(sqrt(n)) worst
    Space: O(1) extra (output list excluded)
    """
    f = []
    d = 2
    while d*d <= n:
        while n % d == 0:
            f.append(d); n //= d
        d += 1 if d == 2 else 2
    if n > 1: f.append(n)
    return f


def sieve(n):
    """Sieve of Eratosthenes up to n (inclusive).

    Time: O(n log log n)
    Space: O(n)
    """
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
    """Primality test by trial division up to sqrt(n).

    Time: O(sqrt(n))
    Space: O(1)
    """
    if n < 2: return False
    i = 2
    while i*i <= n:
        if n % i == 0: return False
        i += 1
    return True


def trapz(f, a, b, n=1000):
    """Trapezoidal rule numerical integration with n partitions.

    Time: O(n)
    Space: O(1)
    """
    h = (b-a)/n
    s = 0.5*(f(a) + f(b))
    for k in range(1, n):
        s += f(a + k*h)
    return s*h


# Singly Linked List
class Node:
    """Node for singly linked list."""
    def __init__(self, v, nxt=None):
        self.v = v
        self.nxt = nxt


class SinglyList:
    """Singly linked list with basic ops.

    push_front: Time O(1) | Space O(1)
    find:       Time O(n) | Space O(1)
    delete:     Time O(n) | Space O(1)
    """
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
    """Insert v into a sorted singly list.

    Time: O(n) to find position
    Space: O(1)
    """
    if not head or v <= head.v:
        return Node(v, head)
    cur = head
    while cur.nxt and cur.nxt.v < v:
        cur = cur.nxt
    cur.nxt = Node(v, cur.nxt)
    return head


def merge_sort_list(head):
    """Top-down merge sort on singly linked list (stable).

    Time: O(n log n)
    Space: O(log n) recursion stack (nodes are reused in-place)
    """
    if not head or not head.nxt: return head
    # split list
    slow, fast = head, head.nxt
    while fast and fast.nxt:
        slow, fast = slow.nxt, fast.nxt.nxt
    mid = slow.nxt; slow.nxt = None
    # conquer
    a = merge_sort_list(head)
    b = merge_sort_list(mid)
    # merge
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
# SECTION 3 — Arrays (1D, triangular, sparse)
# ------------------------------------------------------------

def insert_at(a, i, x):
    """Insert x at index i in list a by shifting right.

    Time: O(n - i) ~ O(n)
    Space: O(1) extra
    """
    a.append(None)
    for k in range(len(a)-1, i, -1):
        a[k] = a[k-1]
    a[i] = x


def delete_at(a, i):
    """Delete element at index i from list a by shifting left.

    Time: O(n - i) ~ O(n)
    Space: O(1)
    """
    for k in range(i, len(a)-1):
        a[k] = a[k+1]
    a.pop()


def idx_lower(i, j):
    """Lower-triangular array (row-major) index for (i,j) with i>=j.

    Time: O(1)
    Space: O(1)
    """
    if i < j: raise ValueError("Require i >= j for lower triangle")
    return i*(i+1)//2 + j


class SparseVec:
    """Sparse vector using dictionary-of-keys.

    set/get average Time: O(1) | Space: O(k) for k nonzeros
    """
    def __init__(self):
        self.map = {}
    def set(self, i, v):
        if v == 0: self.map.pop(i, None)
        else: self.map[i] = v
    def get(self, i):
        return self.map.get(i, 0)


# ------------------------------------------------------------
# SECTION 4 — Stacks & Queues
# ------------------------------------------------------------

class Stack:
    """Array-based stack.

    push/pop/top: Time O(1) amortized | Space O(n)
    """
    def __init__(self): self.a = []
    def push(self, x): self.a.append(x)
    def pop(self): return self.a.pop() if self.a else None
    def top(self): return self.a[-1] if self.a else None
    def empty(self): return not self.a


class Queue:
    """Queue using deque.

    enqueue/dequeue: Time O(1) amortized | Space O(n)
    """
    def __init__(self): self.q = deque()
    def enqueue(self, x): self.q.append(x)
    def dequeue(self): return self.q.popleft() if self.q else None
    def empty(self): return not self.q


class TwoStackQueue:
    """Queue implemented with two stacks.

    enqueue: O(1)
    dequeue: Amortized O(1), Worst O(n) when transferring
    Space: O(n)
    """
    def __init__(self): self.in_s, self.out_s = [], []
    def enqueue(self, x): self.in_s.append(x)
    def dequeue(self):
        if not self.out_s:
            while self.in_s: self.out_s.append(self.in_s.pop())
        return self.out_s.pop() if self.out_s else None


# ------------------------------------------------------------
# SECTION 5 — Sorting Algorithms
# ------------------------------------------------------------

def insertion_sort(a):
    """Insertion sort (in-place, stable).

    Time: O(n^2) worst/avg, O(n) best (nearly sorted)
    Space: O(1)
    """
    for i in range(1, len(a)):
        x, j = a[i], i-1
        while j >= 0 and a[j] > x:
            a[j+1] = a[j]; j -= 1
        a[j+1] = x


def selection_sort(a):
    """Selection sort (in-place).

    Time: O(n^2) best/avg/worst
    Space: O(1)
    """
    n = len(a)
    for i in range(n):
        m = i
        for j in range(i+1, n):
            if a[j] < a[m]: m = j
        a[i], a[m] = a[m], a[i]


def bubble_sort(a):
    """Bubble sort (in-place, stable with swap condition).

    Time: O(n^2) worst/avg, O(n) best (already sorted)
    Space: O(1)
    """
    n = len(a)
    for i in range(n-1):
        swapped = False
        for j in range(n-1-i):
            if a[j] > a[j+1]:
                a[j], a[j+1] = a[j+1], a[j]; swapped = True
        if not swapped: break


def merge_sort(a):
    """Top-down merge sort (stable).

    Time: O(n log n) worst/avg
    Space: O(n) auxiliary for merging
    """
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
    """Lomuto partition.

    Time: O(hi-lo+1)
    Space: O(1)
    """
    p = a[hi]; i = lo
    for j in range(lo, hi):
        if a[j] <= p:
            a[i], a[j] = a[j], a[i]; i += 1
    a[i], a[hi] = a[hi], a[i]
    return i


def quick_sort(a, lo=0, hi=None):
    """Quicksort (recursive, in-place).

    Time: Avg O(n log n), Worst O(n^2)
    Space: O(log n) recursion average, O(n) worst (skewed)
    """
    if hi is None: hi = len(a)-1
    if lo < hi:
        p = _partition(a, lo, hi)
        quick_sort(a, lo, p-1)
        quick_sort(a, p+1, hi)


def _heapify_down(a, i, n):
    """Sift-down for max-heap.

    Time: O(log n)
    Space: O(1)
    """
    while True:
        l, r, m = 2*i+1, 2*i+2, i
        if l < n and a[l] > a[m]: m = l
        if r < n and a[r] > a[m]: m = r
        if m == i: break
        a[i], a[m] = a[m], a[i]; i = m


def heap_sort(a):
    """Heapsort using in-place max-heap.

    Time: O(n log n)
    Space: O(1)
    """
    n = len(a)
    for i in range(n//2 - 1, -1, -1):
        _heapify_down(a, i, n)
    for end in range(n-1, 0, -1):
        a[0], a[end] = a[end], a[0]
        _heapify_down(a, 0, end)


def counting_sort(a, k):
    """Counting sort for keys in [0..k].

    Time: O(n + k)
    Space: O(n + k)
    """
    cnt = [0]*(k+1)
    for x in a: cnt[x] += 1
    out = []
    for v in range(k+1):
        out.extend([v]*cnt[v])
    return out


# ------------------------------------------------------------
# SECTION 6 — Searching Algorithms
# ------------------------------------------------------------

def linear_search(a, key):
    """Scan for key in a.

    Time: O(n)
    Space: O(1)
    """
    for i, v in enumerate(a):
        if v == key: return i
    return -1


def binary_search(a, key):
    """Binary search on sorted a.

    Time: O(log n)
    Space: O(1)
    """
    lo, hi = 0, len(a)-1
    while lo <= hi:
        mid = (lo+hi)//2
        if a[mid] == key: return mid
        if a[mid] < key: lo = mid + 1
        else: hi = mid - 1
    return -1


def interpolation_search(a, key):
    """Interpolation search on uniformly distributed sorted array.

    Average Time: O(log log n) (uniform distribution)
    Worst Time: O(n)
    Space: O(1)
    """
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
    """Separate-chaining hash table.

    put/get/remove: Average Time O(1), Worst O(n) (heavy collisions)
    Space: O(n)
    """
    def __init__(self, cap=16):
        self.buckets = [[] for _ in range(cap)]

    def _idx(self, key):
        return hash(key) % len(self.buckets)

    def put(self, key, val):
        b = self.buckets[self._idx(key)]
        for i, (k, _) in enumerate(b):
            if k == key:
                b[i] = (key, val); return
        b.append((key, val))

    def get(self, key, default=None):
        b = self.buckets[self._idx(key)]
        for k, v in b:
            if k == key: return v
        return default

    def remove(self, key):
        b = self.buckets[self._idx(key)]
        for i, (k, _) in enumerate(b):
            if k == key:
                b.pop(i); return True
        return False


# ------------------------------------------------------------
# SECTION 8 — Recursion
# ------------------------------------------------------------

def factorial(n):
    """Factorial via recursion.

    Time: O(n)
    Space: O(n) recursion depth
    """
    if n <= 1: return 1
    return n * factorial(n-1)


def fib_memo(n, memo=None):
    """Memoized Fibonacci (top-down DP).

    Time: O(n)
    Space: O(n) for memo + recursion
    """
    if memo is None: memo = {}
    if n <= 1: return n
    if n in memo: return memo[n]
    memo[n] = fib_memo(n-1, memo) + fib_memo(n-2, memo)
    return memo[n]


# ------------------------------------------------------------
# SECTION 9 — Backtracking
# ------------------------------------------------------------

def permutations(nums):
    """Generate all permutations via DFS/backtracking.

    Time: O(n * n!)
    Space: O(n) recursion + output
    """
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
    """Generate all subsets (power set).

    Time: O(n * 2^n)
    Space: O(n) recursion + output
    """
    out=[]
    def dfs(i, path):
        if i == len(nums):
            out.append(path.copy()); return
        dfs(i+1, path)
        path.append(nums[i]); dfs(i+1, path); path.pop()
    dfs(0, []); return out


def n_queens(n):
    """Solve N-Queens using backtracking.

    Time: exponential (≈ O(n!) )
    Space: O(n) recursion + O(n) sets
    """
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
# SECTION 10 — Trees (Binary Tree + BST + Traversals)
# ------------------------------------------------------------

class TNode:
    """Binary tree node."""
    def __init__(self, v, L=None, R=None):
        self.v=v; self.L=L; self.R=R


def preorder(root):
    """Preorder traversal (Root, Left, Right).

    Time: O(n)
    Space: O(h) recursion (h = height)
    """
    if not root: return
    visit(root.v); preorder(root.L); preorder(root.R)


def inorder(root):
    """Inorder traversal (Left, Root, Right).

    Time: O(n)
    Space: O(h)
    """
    if not root: return
    inorder(root.L); visit(root.v); inorder(root.R)


def postorder(root):
    """Postorder traversal (Left, Right, Root).

    Time: O(n)
    Space: O(h)
    """
    if not root: return
    postorder(root.L); postorder(root.R); visit(root.v)


def level_order(root):
    """Breadth-first traversal.

    Time: O(n)
    Space: O(w) where w is max width
    """
    if not root: return
    q = deque([root])
    while q:
        node = q.popleft(); visit(node.v)
        if node.L: q.append(node.L)
        if node.R: q.append(node.R)


def bst_insert(root, x):
    """Insert in BST (no duplicates).

    Average Time: O(log n); Worst: O(n) (skewed)
    Space: O(h) recursion
    """
    if not root: return TNode(x)
    if x < root.v: root.L = bst_insert(root.L, x)
    elif x > root.v: root.R = bst_insert(root.R, x)
    return root


def bst_search(root, x):
    """Search in BST.

    Average Time: O(log n); Worst: O(n)
    Space: O(1) iterative
    """
    while root and root.v != x:
        root = root.L if x < root.v else root.R
    return root


def bst_delete(root, x):
    """Delete from BST.

    Average Time: O(log n); Worst: O(n)
    Space: O(h) recursion
    """
    if not root: return None
    if x < root.v: root.L = bst_delete(root.L, x)
    elif x > root.v: root.R = bst_delete(root.R, x)
    else:
        if not root.L: return root.R
        if not root.R: return root.L
        # inorder successor
        s = root.R
        while s.L: s = s.L
        root.v = s.v
        root.R = bst_delete(root.R, s.v)
    return root


# ------------------------------------------------------------
# SECTION 11 — Balanced Trees (AVL exemplar)
# ------------------------------------------------------------

class AVL:
    """AVL tree supporting insert with rebalancing.

    Operations: search/insert/delete all O(log n) time; Space O(n)
    """
    class Node:
        """Node with height field.

        Accessor ops are O(1)
        """
        def __init__(self, v):
            self.v=v; self.L=None; self.R=None; self.h=1

    def height(self, n):
        """Return height of node n.

        Time: O(1)
        """
        return n.h if n else 0

    def rotate_right(self, y):
        """Right rotation.

        Time: O(1)
        Space: O(1)
        """
        x = y.L; T2 = x.R
        x.R = y; y.L = T2
        y.h = 1 + max(self.height(y.L), self.height(y.R))
        x.h = 1 + max(self.height(x.L), self.height(x.R))
        return x

    def rotate_left(self, x):
        """Left rotation.

        Time: O(1)
        Space: O(1)
        """
        y = x.R; T2 = y.L
        y.L = x; x.R = T2
        x.h = 1 + max(self.height(x.L), self.height(x.R))
        y.h = 1 + max(self.height(y.L), self.height(y.R))
        return y

    def balance_factor(self, n):
        """Height-left minus height-right.

        Time: O(1)
        """
        return self.height(n.L) - self.height(n.R)

    def insert(self, root, key):
        """Insert and rebalance AVL tree.

        Time: O(log n)
        Space: O(h) recursion
        """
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
# SECTION 12 — Decision Trees (simple ID3-like skeleton)
# ------------------------------------------------------------

def entropy(labels):
    """Shannon entropy of class labels.

    Time: O(k) for k distinct labels
    Space: O(k)
    """
    n = len(labels)
    if n == 0: return 0.0
    counts = Counter(labels)
    return -sum((c/n)*log2(c/n) for c in counts.values())


def best_split(dataset, features):
    """Choose feature with max information gain (ID3-style).

    Let n = #samples, m = #features, v_f = #distinct values of feature f.
    Time: O( sum_f ( n + v_f ) ) for entropy evaluations (per simple implementation)
    Space: O(n) for partitions (transient)
    """
    base = entropy([y for _, y in dataset])
    best_gain, best_feat = 0.0, None
    for f in features:
        parts = defaultdict(list)
        for x, y in dataset:
            parts[x[f]].append((x, y))
        n = len(dataset)
        new_ent = sum((len(p)/n)*entropy([y for _, y in p]) for p in parts.values())
        gain = base - new_ent
        if gain > best_gain: best_gain, best_feat = gain, f
    return best_feat


class DTNode:
    """Decision tree node. Either a decision on `feat` or leaf with `pred`."""
    def __init__(self, feat=None, pred=None):
        self.feat=feat; self.pred=pred; self.children={}


def majority(labels):
    """Return majority class.

    Time: O(n)
    Space: O(k)
    """
    return Counter(labels).most_common(1)[0][0]


def build_tree(dataset, features):
    """Recursively build decision tree via information gain.

    Time: Depends on branching; roughly O(depth * (n*m)) for this simple form
    Space: O(n) for recursion/partitions
    """
    labels = [y for _, y in dataset]
    if len(set(labels)) == 1:
        return DTNode(pred=labels[0])
    if not features:
        return DTNode(pred=majority(labels))
    f = best_split(dataset, features)
    node = DTNode(feat=f)
    parts = defaultdict(list)
    for x, y in dataset:
        parts[x[f]].append((x, y))
    for val, subset in parts.items():
        node.children[val] = build_tree(subset, features - {f})
    return node


# ------------------------------------------------------------
# SECTION 13 — Network Algorithms (Graphs)
# ------------------------------------------------------------

def dfs_graph(adj, s):
    """Depth-First Search from source s.

    Time: O(V + E)
    Space: O(V) for recursion/visited
    """
    seen=set()
    def dfs(u):
        seen.add(u); visit(u)
        for v in adj.get(u, []):
            if v not in seen: dfs(v)
    dfs(s)


def bfs_graph(adj, s):
    """Breadth-First Search from source s.

    Time: O(V + E)
    Space: O(V)
    """
    seen={s}; q=deque([s])
    while q:
        u=q.popleft(); visit(u)
        for v in adj.get(u, []):
            if v not in seen:
                seen.add(v); q.append(v)


class DSU:
    """Disjoint Set Union (Union-Find) with path compression + union by rank.

    find/union amortized: ~α(n) (inverse Ackermann)
    Space: O(n)
    """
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
    """Minimum Spanning Tree via Kruskal.

    Time: O(E log E) due to sort + near constant DSU
    Space: O(V) for DSU + O(E) for sorted list
    """
    edges = sorted(edges)
    dsu=DSU(n); mst=[]; total=0
    for w,u,v in edges:
        if dsu.union(u,v):
            mst.append((u,v,w)); total+=w
    return mst, total


def prim(adj, start=0):
    """Prim's MST using binary heap.

    Time: O(E log V)
    Space: O(V + E)
    """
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
    """Dijkstra's single-source shortest paths (non-negative weights).

    Time: O(E log V) with binary heap
    Space: O(V)
    """
    INF = float('inf')
    dist = {u: INF for u in adj}
    dist[s]=0
    pq=[(0, s)]
    while pq:
        d,u = heapq.heappop(pq)
        if d != dist[u]: continue
        for v,w in adj.get(u, []):
            if d + w < dist.get(v, INF):
                dist[v] = d + w
                heapq.heappush(pq, (dist[v], v))
    return dist


# ------------------------------------------------------------
# SECTION 14 — Course Material & Source Code (no executable content)
# ------------------------------------------------------------

if __name__ == '__main__':
    # Minimal smoketest
    a = [5,1,4,2,8]
    insertion_sort(a)
    assert a == [1,2,4,5,8]
    # Quick demo of graph BFS/DFS
    g = {0:[1,2], 1:[2], 2:[0,3], 3:[3]}
    bfs_graph(g, 2)
    dfs_graph(g, 2)
    print('prospect.py with complexities: basic checks passed.')
