
import unittest
import importlib

MODULES = [
    'prospect',
    'prospect_nocollections',
    'arrows',
]

class TestDSA(unittest.TestCase):
    def setUp(self):
        # Dynamically import modules fresh for each test class run
        self.mods = [importlib.import_module(m) for m in MODULES]

    # ---------------- Section 2: numerics & lists ----------------
    def test_gcd_lcm_primes(self):
        for mod in self.mods:
            with self.subTest(module=mod.__name__):
                self.assertEqual(mod.gcd(54, 24), 6)
                self.assertEqual(mod.lcm(6, 15), 30)
                self.assertTrue(mod.is_prime_simple(101))
                self.assertFalse(mod.is_prime_simple(1))
                # sieve basic
                primes = mod.sieve(20)
                self.assertEqual(primes, [2,3,5,7,11,13,17,19])

    def test_linked_list_ops(self):
        for mod in self.mods:
            with self.subTest(module=mod.__name__):
                lst = mod.SinglyList()
                for v in [3,2,1]:
                    lst.push_front(v)   # list = 1->2->3
                self.assertIsNotNone(lst.find(2))
                self.assertTrue(lst.delete(2))
                self.assertIsNone(lst.find(2))
                # sorted insert into 1->3
                head = lst.head
                head = mod.sorted_insert(head, 2)
                # merge sort linked list
                head = mod.merge_sort_list(head)
                # collect values
                cur, vals = head, []
                while cur:
                    vals.append(cur.v); cur = cur.nxt
                self.assertEqual(vals, [1,2,3])

    # ---------------- Section 3: arrays ----------------
    def test_array_ops_and_sparse(self):
        for mod in self.mods:
            with self.subTest(module=mod.__name__):
                a = [1,2,4]
                mod.insert_at(a, 2, 3)  # [1,2,3,4]
                self.assertEqual(a, [1,2,3,4])
                mod.delete_at(a, 1)     # [1,3,4]
                self.assertEqual(a, [1,3,4])
                # triangular index (lower)
                self.assertEqual(mod.idx_lower(3, 1), 3*4//2 + 1)
                # sparse vec
                sv = mod.SparseVec()
                sv.set(10, 7)
                self.assertEqual(sv.get(10), 7)
                sv.set(10, 0)
                self.assertEqual(sv.get(10), 0)

    # ---------------- Section 4: stacks & queues ----------------
    def test_stack_and_queues(self):
        for mod in self.mods:
            with self.subTest(module=mod.__name__):
                s = mod.Stack(); s.push(1); s.push(2)
                self.assertEqual(s.top(), 2)
                self.assertEqual(s.pop(), 2)
                self.assertEqual(s.pop(), 1)
                self.assertIsNone(s.pop())
                q = mod.Queue(); q.enqueue(1); q.enqueue(2)
                self.assertEqual(q.dequeue(), 1)
                self.assertEqual(q.dequeue(), 2)
                self.assertIsNone(q.dequeue())
                tq = mod.TwoStackQueue(); tq.enqueue(5); tq.enqueue(6)
                self.assertEqual(tq.dequeue(), 5)
                self.assertEqual(tq.dequeue(), 6)
                self.assertIsNone(tq.dequeue())

    # ---------------- Section 5: sorting ----------------
    def test_sorting_algorithms(self):
        for mod in self.mods:
            with self.subTest(module=mod.__name__):
                data = [5,1,4,2,8,0,2]
                expected = sorted(data)
                a1 = data.copy(); mod.insertion_sort(a1); self.assertEqual(a1, expected)
                a2 = data.copy(); mod.selection_sort(a2); self.assertEqual(a2, expected)
                a3 = data.copy(); mod.bubble_sort(a3);    self.assertEqual(a3, expected)
                a4 = mod.merge_sort(data.copy());          self.assertEqual(a4, expected)
                a5 = data.copy(); mod.quick_sort(a5);      self.assertEqual(a5, expected)
                a6 = data.copy(); mod.heap_sort(a6);       self.assertEqual(a6, expected)
                # counting sort needs a range [0..k]
                arr = [3,1,2,0,2,1,3,0]
                self.assertEqual(mod.counting_sort(arr, 3), sorted(arr))

    # ---------------- Section 6: searching ----------------
    def test_searching(self):
        for mod in self.mods:
            with self.subTest(module=mod.__name__):
                a = [1,3,4,6,8,9]
                self.assertEqual(mod.linear_search(a, 6), 3)
                self.assertEqual(mod.binary_search(a, 6), 3)
                # interpolation search on near-uniform array
                self.assertEqual(mod.interpolation_search(a, 8), 4)
                self.assertEqual(mod.interpolation_search(a, 7), -1)

    # ---------------- Section 7: hash table ----------------
    def test_hash_table(self):
        for mod in self.mods:
            with self.subTest(module=mod.__name__):
                ht = mod.HashTable(8)
                ht.put('a', 1); ht.put('b', 2)
                self.assertEqual(ht.get('a'), 1)
                self.assertEqual(ht.get('b'), 2)
                ht.put('a', 3)
                self.assertEqual(ht.get('a'), 3)
                self.assertTrue(ht.remove('a'))
                self.assertIsNone(ht.get('a'))
                self.assertFalse(ht.remove('z'))
    
    def test_customer_report_performance(self):
        """Q1 - Test CustomerReport performance characteristics and improvements"""
        for mod in self.mods:
            with self.subTest(module=mod.__name__):
                # Skip if module doesn't have CustomerReport
                if not hasattr(mod, 'CustomerReport'):
                    self.skipTest(f"{mod.__name__} doesn't have CustomerReport class")
                
                # Test data
                test_size = 100000
                test_customers = [f"customer_{i}" for i in range(test_size)]
                
                # Current implementation analysis
                cr = mod.CustomerReport()
                
                # Test insertion time - should be O(1) average case
                for i, cust in enumerate(test_customers):
                    cr.put(cust, {"id": i, "history": [i] * 100})  # Add some data
                
                # Test lookup time - should be O(1) average case
                for cust in test_customers:
                    self.assertIsNotNone(cr.get(cust))
                
                # Test non-existent key - should be O(1) average case
                self.assertIsNone(cr.get("nonexistent_customer"))
                
                # Test that the hash function distributes well
                bucket_sizes = [len(bucket) for bucket in cr.customers if bucket]
                if bucket_sizes:  # Only check if we have any buckets
                    avg_bucket_size = sum(bucket_sizes) / len(bucket_sizes)
                    max_bucket_size = max(bucket_sizes)
                    # Verify that the distribution is reasonable
                    self.assertLessEqual(max_bucket_size, 2 * avg_bucket_size, 
                                      "Hash distribution is uneven, consider a better hash function")
                
                # Test removal
                for cust in test_customers[:test_size//2]:  # Remove half
                    self.assertTrue(cr.remove(cust))
                
                # Verify removal
                for i, cust in enumerate(test_customers):
                    if i < test_size//2:
                        self.assertFalse(cr.contains(cust))
                    else:
                        self.assertTrue(cr.contains(cust))

    # ---------------- Section 8: recursion ----------------
    def test_recursion(self):
        for mod in self.mods:
            with self.subTest(module=mod.__name__):
                self.assertEqual(mod.factorial(0), 1)
                self.assertEqual(mod.factorial(5), 120)
                self.assertEqual(mod.fib_memo(10), 55)

    # ---------------- Section 9: backtracking ----------------
    def test_backtracking(self):
        for mod in self.mods:
            with self.subTest(module=mod.__name__):
                perms = mod.permutations([1,2,3])
                self.assertEqual(len(perms), 6)
                ss = mod.subsets([1,2])
                # Power set has 4 subsets
                self.assertEqual(len(ss), 4)
                # n-queens small case
                sols = mod.n_queens(4)
                self.assertTrue(len(sols) >= 2)

    # ---------------- Section 10/11: trees & AVL ----------------
    def _collect_inorder(self, mod, root):
        out = []
        def recur(n):
            if not n: return
            recur(n.L); out.append(n.v); recur(n.R)
        recur(root)
        return out

    def _check_avl_balanced(self, mod, node):
        # returns (height, balanced_boolean)
        if not node:
            return 0, True
        hl, bl = self._check_avl_balanced(mod, node.L)
        hr, br = self._check_avl_balanced(mod, node.R)
        h = 1 + max(hl, hr)
        return h, bl and br and abs(hl-hr) <= 1

    def test_bst_and_avl(self):
        for mod in self.mods:
            with self.subTest(module=mod.__name__):
                # BST
                root = None
                for v in [5,3,7,2,4,6,8]:
                    root = mod.bst_insert(root, v)
                self.assertIsNotNone(mod.bst_search(root, 4))
                root = mod.bst_delete(root, 7)
                self.assertIsNone(mod.bst_search(root, 7))
                self.assertEqual(self._collect_inorder(mod, root), [2,3,4,5,6,8])
                # AVL
                if hasattr(mod, 'AVL'):
                    avl = mod.AVL(); r = None
                    for v in [10,20,30,40,50,25]:
                        r = avl.insert(r, v)
                    h, balanced = self._check_avl_balanced(mod, r)
                    self.assertTrue(balanced)

    # ---------------- Section 12: decision trees ----------------
    def test_decision_tree_build(self):
        for mod in self.mods:
            with self.subTest(module=mod.__name__):
                # Tiny dataset: color -> fruit
                dataset = [({'color':'red'}, 'apple'),
                           ({'color':'yellow'}, 'banana'),
                           ({'color':'red'}, 'apple')]
                features = {'color'}
                root = mod.build_tree(dataset, features)
                self.assertIsNotNone(root)
                self.assertTrue((root.feat == 'color') or (root.pred in ['apple','banana']))

    # ---------------- Section 13: graphs ----------------
    def test_graph_algorithms(self):
        for mod in self.mods:
            with self.subTest(module=mod.__name__):
                # monkeypatch visit to collect traversal order
                order = []
                def collector(x):
                    order.append(x)
                mod.visit = collector
                adj = {
                    0:[1,2],
                    1:[2],
                    2:[0,3],
                    3:[3]
                }
                mod.bfs_graph(adj, 2)
                self.assertEqual(order, [2,0,3,1,3])[:4]  # allow last self-loop visit
                order.clear()
                mod.dfs_graph(adj, 2)
                self.assertTrue(order[0] == 2)
                # MST via Kruskal/Prim on a simple square with diagonal
                n = 4
                edges = [
                    (1,0,1),(4,0,2),(3,0,3),
                    (2,1,2),(5,1,3),
                    (1,2,3)
                ]
                mst, total = mod.kruskal(n, edges[:])
                self.assertEqual(total, 1+1+2)  # 4
                adj_w = {
                    0:[(1,1),(2,4),(3,3)],
                    1:[(0,1),(2,2),(3,5)],
                    2:[(0,4),(1,2),(3,1)],
                    3:[(0,3),(1,5),(2,1)],
                }
                mst2, total2 = mod.prim(adj_w, 0)
                self.assertEqual(total2, 4)
                # Dijkstra on non-negative weights
                dist = mod.dijkstra(adj_w, 0)
                self.assertEqual(dist[0], 0)
                self.assertEqual(dist[1], 1)
                self.assertEqual(dist[2], 3)  # 0->1->2
                self.assertEqual(dist[3], 4)  # 0->1->2->3 (1+2+1)


    # ---------------- Section 12: Big-O Advisor Tests ----------------
    def test_big_o_advisor_extended(self):
        """Test extended Big-O advisor with all prospect_nocollections data structures and algorithms"""
        from big_o_advisor_validator import recommend, ProblemSpec
        
        # Test DSU recommendation
        spec_dsu = ProblemSpec(
            n=1000,
            operations={"union": 10.0, "find": 10.0}
        )
        rec_dsu = recommend(spec_dsu)
        self.assertEqual(rec_dsu.data_structure, "DSU")
        self.assertIn("find", rec_dsu.theoretical_costs)
        self.assertIn("union", rec_dsu.theoretical_costs)
        
        # Test Queue recommendation
        spec_queue = ProblemSpec(
            n=1000,
            operations={"enqueue": 5.0, "dequeue": 5.0}
        )
        rec_queue = recommend(spec_queue)
        self.assertIn(rec_queue.data_structure, ["Queue", "SimpleQueue"])
        
        # Test Stack recommendation
        spec_stack = ProblemSpec(
            n=1000,
            operations={"push": 5.0, "pop": 5.0}
        )
        rec_stack = recommend(spec_stack)
        self.assertEqual(rec_stack.data_structure, "Stack")
        
        # Test AVL recommendation for ordered data
        spec_avl = ProblemSpec(
            n=1000,
            operations={"insert": 3.0, "search": 3.0, "range_query": 2.0},
            order_required=True
        )
        rec_avl = recommend(spec_avl)
        self.assertEqual(rec_avl.data_structure, "AVL")
        
        # Test HashTable recommendation
        spec_hash = ProblemSpec(
            n=1000,
            operations={"get_item": 5.0, "set_item": 3.0, "membership": 2.0}
        )
        rec_hash = recommend(spec_hash)
        self.assertEqual(rec_hash.data_structure, "HashTable")
        
        # Test SparseVec recommendation
        spec_sparse = ProblemSpec(
            n=10000,
            operations={"sparse_access": 5.0, "sparse_set": 3.0}
        )
        rec_sparse = recommend(spec_sparse)
        self.assertEqual(rec_sparse.data_structure, "SparseVec")
        
        # Test SinglyList recommendation
        spec_linked = ProblemSpec(
            n=1000,
            operations={"push_front": 5.0, "find": 2.0}
        )
        rec_linked = recommend(spec_linked)
        self.assertEqual(rec_linked.data_structure, "SinglyList")
        
        # Test sorting algorithms recommendation
        spec_sort = ProblemSpec(
            n=1000,
            operations={"sort": 5.0}
        )
        rec_sort = recommend(spec_sort)
        self.assertTrue(any("insertion_sort" in algo for algo in rec_sort.algorithms))
        self.assertTrue(any("merge_sort" in algo for algo in rec_sort.algorithms))
        self.assertTrue(any("quick_sort" in algo for algo in rec_sort.algorithms))
        
        # Test graph algorithms recommendation
        spec_graph = ProblemSpec(
            n=100,
            operations={"search": 1.0},
            graph={"shortest_path": True, "weighted": False}
        )
        rec_graph = recommend(spec_graph)
        self.assertTrue(any("BFS" in algo for algo in rec_graph.algorithms))
        
        # Test MST algorithms
        spec_mst = ProblemSpec(
            n=100,
            operations={"search": 1.0},
            graph={"mst": True}
        )
        rec_mst = recommend(spec_mst)
        self.assertTrue(any("Kruskal" in algo for algo in rec_mst.algorithms))
        self.assertTrue(any("Prim" in algo for algo in rec_mst.algorithms))
        
        # Test mathematical algorithms
        spec_math = ProblemSpec(
            n=100,
            operations={"gcd": 3.0, "fibonacci": 2.0, "factorial": 1.0}
        )
        rec_math = recommend(spec_math)
        self.assertTrue(any("Euclidean algorithm" in algo for algo in rec_math.algorithms))
        self.assertTrue(any("Fibonacci with memoization" in algo for algo in rec_math.algorithms))
        
        # Test backtracking algorithms
        spec_backtrack = ProblemSpec(
            n=10,
            operations={"permutations": 3.0, "subsets": 2.0, "n_queens": 1.0}
        )
        rec_backtrack = recommend(spec_backtrack)
        self.assertTrue(any("permutations" in algo for algo in rec_backtrack.algorithms))
        self.assertTrue(any("subsets" in algo for algo in rec_backtrack.algorithms))
        
        # Test decision tree algorithms
        spec_dt = ProblemSpec(
            n=1000,
            operations={"entropy": 2.0, "decision_tree": 3.0}
        )
        rec_dt = recommend(spec_dt)
        self.assertTrue(any("entropy" in algo for algo in rec_dt.algorithms))
        self.assertTrue(any("decision tree" in algo for algo in rec_dt.algorithms))
    
    def test_cost_table_completeness(self):
        """Test that all data structures from prospect_nocollections.py are in COST_TABLE"""
        from big_o_advisor_validator import COST_TABLE
        
        expected_structures = [
            "SimpleQueue", "SinglyList", "SparseVec", "Stack", "Queue",
            "TwoStackQueue", "HashTable", "BST", "AVL", "DSU"
        ]
        
        for structure in expected_structures:
            self.assertIn(structure, COST_TABLE, f"Missing {structure} in COST_TABLE")
            # Check that each structure has at least one operation defined
            self.assertGreater(len(COST_TABLE[structure]), 0, f"No operations defined for {structure}")
    
    def test_big_o_validation_integration(self):
        """Test big_o validation with extended data structures"""
        from big_o_advisor_validator import recommend_and_validate, ProblemSpec
        
        # Test with a sorting problem
        spec = ProblemSpec(
            n=1000,
            operations={"sort": 5.0}
        )
        
        rec, validation = recommend_and_validate(spec, use_big_o=False)  # Skip big_o for test reliability
        
        self.assertIsNotNone(rec)
        self.assertEqual(rec.data_structure, "HashTable")  # HashTable is chosen for general operations
        self.assertGreater(len(rec.algorithms), 0)
        
        # Test with queue operations
        spec_queue = ProblemSpec(
            n=1000,
            operations={"enqueue": 5.0, "dequeue": 5.0}
        )
        
        rec_queue, validation_queue = recommend_and_validate(spec_queue, use_big_o=False)
        self.assertIn(rec_queue.data_structure, ["Queue", "SimpleQueue"])
        
        # Test with union-find operations
        spec_dsu = ProblemSpec(
            n=1000,
            operations={"union": 5.0, "find": 5.0}
        )
        
        rec_dsu, validation_dsu = recommend_and_validate(spec_dsu, use_big_o=False)
        self.assertEqual(rec_dsu.data_structure, "DSU")

    def test_question2(self):
        # Testcase for question 2 in arrows.py
        from big_o_advisor_validator import recommend_and_validate, ProblemSpec, recommend
        # spec as per question 2 in arrows.py
        spec = ProblemSpec(
            n=6000,
            operations={"traversal": 5.0, "insert": 1.0, "delete": 1.0, "search": 3.0},
            #range_queries=True,
            updates_heavy=True,
            memory_sensitive=True
        )
        advice = recommend(spec)
        print(advice)
        rec, validation = recommend_and_validate(spec, use_big_o=True, min_n=1_000, max_n=10_000)
        print('=== Comprehensive Test ===')
        print(f'Data Structure: {rec.data_structure}')
        print(f'No of Algorithms: {len(rec.algorithms)} recommended')
        print(f'Algorithms: {rec.algorithms}')
        print(f'Theoretical Costs: {len(rec.theoretical_costs)} operations defined')
        print(f'Theoretical Cost Details: {rec.theoretical_costs}')
        print(f'Notes: {len(rec.notes)} recommendation notes')
        print(f'Validation: {validation.message}')
        #print(f'Validation Results: {validation.results}')
        # Access best values for each algorithm
        for algo_name, algo_results in validation.results.items():
            print(f'Algorithm {algo_name} best: {algo_results["best"]}')
        
        # Or access a specific algorithm if you know the name
        # print(f'Iterate best: {validation.results["iterate"]["best"]}')
        #self.assertEqual(rec.data_structure, "AVL")
        self.assertEqual(validation.message, "OK")

if __name__ == '__main__':
    unittest.main(verbosity=2)
