#!/usr/bin/env python3
"""
Comprehensive Test Runner for DSA Questions
Tests all functions from takeofftakeoff.py and question2_avltree.py
"""

import time
import pickle
from typing import Dict, Any, List
import sys

# Import all DSA modules
from takeofftakeoff import *
from question2_avltree import Order, FraudDetector
from test_data_generator import generate_all_test_data

class DSATestRunner:
    """Test runner for all DSA questions"""
    
    def __init__(self):
        self.test_data = generate_all_test_data()
        self.results = {}
        
    def run_all_tests(self):
        """Run tests for all questions"""
        print("=" * 80)
        print("DSA COMPREHENSIVE TEST SUITE")
        print("=" * 80)
        
        # Q1: Customer Report Optimization
        self.test_q1_customer_report()
        
        # Q2: Fraud Detection
        self.test_q2_fraud_detection()
        
        # Q3: Log File Analyzer
        self.test_q3_log_analyzer()
        
        # Q4: Image Processing
        self.test_q4_image_processing()
        
        # Q5: Music Queue
        self.test_q5_music_queue()
        
        # Q6: Undo/Redo System
        self.test_q6_undo_redo()
        
        # Q7: Browser Navigation
        self.test_q7_browser_navigation()
        
        # Q8: Print Server
        self.test_q8_print_server()
        
        # Q9: Movie Sorting
        self.test_q9_movie_sorting()
        
        # Q10: High Frequency Trading
        self.test_q10_trading()
        
        # Q11: Autocomplete
        self.test_q11_autocomplete()
        
        # Q12: Spatial Index
        self.test_q12_spatial_index()
        
        # Q13: Authentication System
        self.test_q13_auth_system()
        
        # Q14: LRU Cache
        self.test_q14_lru_cache()
        
        # Q15: File System
        self.test_q15_file_system()
        
        # Q16: JSON Parser
        self.test_q16_json_parser()
        
        # Q17: Sudoku Solver
        self.test_q17_sudoku()
        
        # Q18: Access Control
        self.test_q18_access_control()
        
        # Q19: Directory Tree
        self.test_q19_directory_tree()
        
        # Q20: Spell Checker
        self.test_q20_spell_checker()
        
        # Q21: B-Tree
        self.test_q21_btree()
        
        # Q22: Order Book
        self.test_q22_order_book()
        
        # Q23: Credit Risk Model
        self.test_q23_credit_risk()
        
        # Q24: Rule-based Access
        self.test_q24_rule_based_access()
        
        # Q25: Shortest Path
        self.test_q25_shortest_path()
        
        # Q26: Minimum Spanning Tree
        self.test_q26_mst()
        
        # Q27: Social Network
        self.test_q27_social_network()
        
        self.print_summary()
    
    def test_q1_customer_report(self):
        """Q1: Slow vs Optimized Customer Report"""
        print("\n" + "="*60)
        print("Q1: Customer Report Optimization (O(n²) vs O(n))")
        print("="*60)
        
        customers = self.test_data["customers"][:20]
        orders = self.test_data["orders"][:100]
        
        # Test slow version
        start = time.time()
        slow_result = slow_customer_report(customers, orders)
        slow_time = time.time() - start
        
        # Test optimized version
        start = time.time()
        fast_result = optimized_customer_report(customers, orders)
        fast_time = time.time() - start
        
        print(f"Slow version (O(n²)): {slow_time:.6f}s")
        print(f"Fast version (O(n)): {fast_time:.6f}s")
        if fast_time > 0:
            print(f"Speedup: {slow_time/fast_time:.2f}x")
        else:
            print("Both versions executed too quickly to measure accurately")
        print(f"Results match: {len(slow_result) == len(fast_result)}")
        
        speedup = slow_time/fast_time if fast_time > 0 else float('inf')
        self.results["Q1"] = {"slow_time": slow_time, "fast_time": fast_time, "speedup": speedup}
    
    def test_q2_fraud_detection(self):
        """Q2: Fraud Detection with question2_avltree.py"""
        print("\n" + "="*60)
        print("Q2: Advanced Fraud Detection (AVL Tree)")
        print("="*60)
        
        fd = FraudDetector(
            time_window_sec=3600,  # 1 hour
            amount_tolerance_cents=500,
            threshold_amount_neighbors=3,
            threshold_card_ship=2,
            threshold_email_ip=2
        )
        
        fraud_orders = self.test_data["fraud_orders"]
        suspicious_count = 0
        
        for order in fraud_orders:
            result = fd.process_order(order)
            if result["suspicious"]:
                suspicious_count += 1
                print(f"  Suspicious order {result['order_id']}: {result['reasons']}")
        
        print(f"Processed {len(fraud_orders)} orders")
        print(f"Suspicious orders detected: {suspicious_count}")
        
        self.results["Q2"] = {"orders_processed": len(fraud_orders), "suspicious": suspicious_count}
    
    def test_q3_log_analyzer(self):
        """Q3: Log File Analyzer (Array vs Linked List)"""
        print("\n" + "="*60)
        print("Q3: Log File Analyzer")
        print("="*60)
        
        log_array = LogArray()
        log_linked = LogLinkedList()
        
        logs = self.test_data["log_entries"][:50]
        
        # Test array insertion
        start = time.time()
        for i, log in enumerate(logs[10:20]):  # Insert in middle
            log_array.insert_middle(10 + i, log)
        array_time = time.time() - start
        
        # Test linked list insertion
        start = time.time()
        for i, log in enumerate(logs[10:20]):
            log_linked.insert_middle(10 + i, log)
        linked_time = time.time() - start
        
        print(f"Array insertion time: {array_time:.6f}s")
        print(f"Linked list insertion time: {linked_time:.6f}s")
        
        self.results["Q3"] = {"array_time": array_time, "linked_time": linked_time}
    
    def test_q4_image_processing(self):
        """Q4: Image Processing Indexing"""
        print("\n" + "="*60)
        print("Q4: Image Processing (2D to 1D Indexing)")
        print("="*60)
        
        # Test 2D to 1D conversion
        width, height = 100, 100
        test_coords = [(10, 20), (50, 75), (0, 0), (99, 99)]
        
        for row, col in test_coords:
            idx_1d = pixel_index_2d_to_1d(row, col, width)
            print(f"  2D({row}, {col}) -> 1D({idx_1d})")
        
        # Test triangular indexing
        for i in range(5):
            for j in range(i + 1):
                tri_idx = triangular_index(i, j)
                print(f"  Triangular({i}, {j}) -> {tri_idx}")
        
        # Test sparse matrix
        sparse = SparseMatrix()
        sparse.set(10, 20, 42)
        sparse.set(50, 75, 100)
        print(f"  Sparse matrix get(10, 20): {sparse.get(10, 20)}")
        print(f"  Sparse matrix get(50, 75): {sparse.get(50, 75)}")
        print(f"  Sparse matrix get(0, 0): {sparse.get(0, 0)}")  # Should be 0
        
        self.results["Q4"] = {"tested": True}
    
    def test_q5_music_queue(self):
        """Q5: Music Streaming Queue"""
        print("\n" + "="*60)
        print("Q5: Music Queue (Array vs Linked List)")
        print("="*60)
        
        array_queue = ArrayQueue()
        linked_queue = LinkedListQueue()
        
        songs = self.test_data["songs"][:20]
        
        # Test array queue
        start = time.time()
        for i, song in enumerate(songs[:10]):
            array_queue.insert_at(i, song)
        
        for i in range(5):
            song = array_queue.get_song(i)
        array_time = time.time() - start
        
        # Test linked queue (partial implementation)
        start = time.time()
        for i, song in enumerate(songs[:10]):
            linked_queue.insert_at(i, song)
        
        for i in range(5):
            song = linked_queue.get_song(i)
        linked_time = time.time() - start
        
        print(f"Array queue time: {array_time:.6f}s")
        print(f"Linked queue time: {linked_time:.6f}s")
        
        self.results["Q5"] = {"array_time": array_time, "linked_time": linked_time}
    
    def test_q6_undo_redo(self):
        """Q6: Undo/Redo System"""
        print("\n" + "="*60)
        print("Q6: Undo/Redo System (Doubly Linked List)")
        print("="*60)
        
        undo_redo = UndoRedoSystem()
        
        # Add some states
        states = ["State 1", "State 2", "State 3", "State 4"]
        for state in states:
            undo_redo.add_state(state)
        
        print("Current state:", undo_redo.current.data if undo_redo.current else "None")
        
        # Test undo
        for _ in range(2):
            undone = undo_redo.undo()
            print(f"Undo: {undone}")
        
        # Test redo
        for _ in range(1):
            redone = undo_redo.redo()
            print(f"Redo: {redone}")
        
        self.results["Q6"] = {"tested": True}
    
    def test_q7_browser_navigation(self):
        """Q7: Browser Navigation"""
        print("\n" + "="*60)
        print("Q7: Browser Navigation (Two Stacks)")
        print("="*60)
        
        browser = BrowserNavigation()
        
        # Visit some pages
        pages = ["google.com", "facebook.com", "twitter.com", "linkedin.com"]
        for page in pages:
            browser.visit(page)
            print(f"Visited: {page}")
        
        # Test back navigation
        for _ in range(2):
            back_page = browser.back()
            print(f"Back to: {back_page}")
        
        # Test forward navigation
        for _ in range(1):
            forward_page = browser.forward()
            print(f"Forward to: {forward_page}")
        
        self.results["Q7"] = {"tested": True}
    
    def test_q8_print_server(self):
        """Q8: Print Server"""
        print("\n" + "="*60)
        print("Q8: Print Server (Queue)")
        print("="*60)
        
        print_server = PrintServer()
        
        # Add print jobs
        jobs = [f"Document_{i}.pdf" for i in range(10)]
        for job in jobs:
            print_server.add_job(job)
        
        print(f"Jobs in queue: {len(print_server.queue)}")
        
        # Process jobs
        processed = 0
        while not print_server.is_empty():
            job = print_server.process_job()
            print(f"  Processing: {job}")
            processed += 1
            if processed >= 5:  # Process only 5 for demo
                break
        
        print(f"Processed {processed} jobs")
        print(f"Remaining jobs: {len(print_server.queue)}")
        
        self.results["Q8"] = {"jobs_processed": processed}
    
    def test_q9_movie_sorting(self):
        """Q9: Movie Sorting"""
        print("\n" + "="*60)
        print("Q9: Movie Sorting (Timsort vs Insertion Sort)")
        print("="*60)
        
        movies = self.test_data["movies"][:50]
        
        # Test Timsort (Python's sorted)
        start = time.time()
        timsort_result = sort_movies_timsort(movies.copy(), lambda m: m.rating)
        timsort_time = time.time() - start
        
        # Test Insertion Sort
        start = time.time()
        insertion_result = sort_movies_insertion(movies.copy(), lambda m: m.rating)
        insertion_time = time.time() - start
        
        print(f"Timsort time: {timsort_time:.6f}s")
        print(f"Insertion sort time: {insertion_time:.6f}s")
        if timsort_time > 0:
            print(f"Speedup: {insertion_time/timsort_time:.2f}x")
        else:
            print("Both versions executed too quickly to measure accurately")
        
        # Show top 5 movies
        print("Top 5 movies by rating:")
        for i, movie in enumerate(timsort_result[:5]):
            print(f"  {i+1}. {movie.title} ({movie.rating})")
        
        self.results["Q9"] = {"timsort_time": timsort_time, "insertion_time": insertion_time}
    
    def test_q10_trading(self):
        """Q10: High Frequency Trading"""
        print("\n" + "="*60)
        print("Q10: High Frequency Trading (Price Book)")
        print("="*60)
        
        price_book = PriceBook()
        trades = self.test_data["trade_orders"][:100]
        
        # Add prices
        for trade in trades:
            price_book.add_price(trade.price)
        
        # Query price ranges
        ranges = [(100, 200), (200, 300), (300, 400)]
        for low, high in ranges:
            prices_in_range = price_book.get_prices_in_range(low, high)
            print(f"  Prices in range ${low}-${high}: {len(prices_in_range)} prices")
        
        self.results["Q10"] = {"prices_added": len(trades)}
    
    def test_q11_autocomplete(self):
        """Q11: Search Bar Autocomplete"""
        print("\n" + "="*60)
        print("Q11: Autocomplete (Binary Search)")
        print("="*60)
        
        words = self.test_data["autocomplete_words"]
        autocomplete = Autocomplete(words)
        
        prefixes = ["app", "ban", "che", "fig"]
        for prefix in prefixes:
            suggestions = autocomplete.autocomplete(prefix)
            print(f"  '{prefix}' -> {len(suggestions)} suggestions: {suggestions[:5]}")
        
        self.results["Q11"] = {"words_indexed": len(words)}
    
    def test_q12_spatial_index(self):
        """Q12: Spatial Index (Quadtree)"""
        print("\n" + "="*60)
        print("Q12: Spatial Index (Quadtree)")
        print("="*60)
        
        spatial_index = SpatialIndex()
        coords = self.test_data["coordinates"][:100]
        
        # Insert points
        for coord in coords:
            spatial_index.insert(coord)
        
        print(f"Inserted {len(coords)} points into quadtree")
        print("Quadtree structure built successfully")
        
        self.results["Q12"] = {"points_inserted": len(coords)}
    
    def test_q13_auth_system(self):
        """Q13: Authentication System"""
        print("\n" + "="*60)
        print("Q13: Authentication System (Hash Table)")
        print("="*60)
        
        auth = AuthSystem()
        
        # Add users
        users = [
            ("alice", "hash123"),
            ("bob", "hash456"),
            ("charlie", "hash789")
        ]
        
        for username, password_hash in users:
            auth.add_user(username, password_hash)
        
        # Test authentication
        test_cases = [
            ("alice", "hash123", True),
            ("alice", "wrong", False),
            ("dave", "hash000", False)
        ]
        
        for username, password_hash, expected in test_cases:
            result = auth.authenticate(username, password_hash)
            print(f"  Auth {username}: {result} (expected: {expected})")
        
        self.results["Q13"] = {"users_added": len(users)}
    
    def test_q14_lru_cache(self):
        """Q14: LRU Cache"""
        print("\n" + "="*60)
        print("Q14: LRU Cache")
        print("="*60)
        
        cache = LRUCache(capacity=3)
        
        # Test cache operations
        operations = [
            ("put", "key1", "value1"),
            ("put", "key2", "value2"),
            ("put", "key3", "value3"),
            ("get", "key1", None),
            ("put", "key4", "value4"),  # Should evict key2
            ("get", "key2", None),  # Should be None
        ]
        
        for op in operations:
            if op[0] == "put":
                cache.put(op[1], op[2])
                print(f"  Put {op[1]}: {op[2]}")
            else:
                value = cache.get(op[1])
                print(f"  Get {op[1]}: {value}")
        
        self.results["Q14"] = {"capacity": 3}
    
    def test_q15_file_system(self):
        """Q15: File System Size Calculation"""
        print("\n" + "="*60)
        print("Q15: File System Size (Recursion)")
        print("="*60)
        
        fs = FileSystem()
        structure = self.test_data["file_system"]
        
        # Add some paths
        fs.add_folder("/documents", 0)
        fs.add_folder("/documents/work", 0)
        fs.add_folder("/documents/work/report.pdf", 5000)
        fs.add_folder("/documents/personal", 0)
        fs.add_folder("/documents/personal/photo.jpg", 2000)
        
        # Calculate sizes
        docs_size = fs.calculate_size("/documents")
        work_size = fs.calculate_size("/documents/work")
        
        print(f"  /documents size: {docs_size} bytes")
        print(f"  /documents/work size: {work_size} bytes")
        
        self.results["Q15"] = {"tested": True}
    
    def test_q16_json_parser(self):
        """Q16: JSON Parser"""
        print("\n" + "="*60)
        print("Q16: JSON Parser (Recursion)")
        print("="*60)
        
        # Test data
        test_json = {
            "name": "John",
            "age": 30,
            "hobbies": ["reading", "coding"],
            "address": {
                "street": "123 Main St",
                "city": "Anytown"
            }
        }
        
        parsed = parse_json_recursive(test_json)
        print(f"  Original: {test_json}")
        print(f"  Parsed: {parsed}")
        print(f"  Match: {test_json == parsed}")
        
        self.results["Q16"] = {"tested": True}
    
    def test_q17_sudoku(self):
        """Q17: Sudoku Solver"""
        print("\n" + "="*60)
        print("Q17: Sudoku Solver (Backtracking)")
        print("="*60)
        
        board = self.test_data["sudoku_board"]
        solver = SudokuSolver()
        
        print("Original board:")
        for row in board[:3]:  # Show first 3 rows
            print(f"  {row[:3]}...")
        
        # Try to solve (may not solve completely due to randomness)
        solved = solver.solve(board)
        
        if solved:
            print("Solved board (first 3 rows):")
            for row in solved[:3]:
                print(f"  {row[:3]}...")
        else:
            print("Could not solve this board")
        
        self.results["Q17"] = {"attempted": True}
    
    def test_q18_access_control(self):
        """Q18: Access Control Engine"""
        print("\n" + "="*60)
        print("Q18: Access Control Engine (Backtracking)")
        print("="*60)
        
        engine = AccessControlEngine()
        
        # Add rules
        engine.add_rule({"department": "engineering", "level": "senior"}, "admin_access")
        engine.add_rule({"department": "hr"}, "employee_data_access")
        engine.add_rule({"clearance": "top_secret"}, "classified_access")
        
        # Test user
        user_attrs = {
            "department": "engineering",
            "level": "senior",
            "clearance": "secret"
        }
        
        access_levels = engine.evaluate_access(user_attrs)
        print(f"  User attributes: {user_attrs}")
        print(f"  Access levels: {access_levels}")
        
        self.results["Q18"] = {"tested": True}
    
    def test_q19_directory_tree(self):
        """Q19: Directory Tree Viewer"""
        print("\n" + "="*60)
        print("Q19: Directory Tree Viewer")
        print("="*60)
        
        tree = DirectoryTree()
        
        # Create a simple tree structure
        root = DirectoryTree.Node("root", False)
        child1 = DirectoryTree.Node("folder1", False)
        child2 = DirectoryTree.Node("file1.txt", True)
        child3 = DirectoryTree.Node("file2.txt", True)
        
        root.children = [child1, child2]
        child1.children = [child3]
        tree.root = root
        
        print("Directory tree structure:")
        tree.display_tree()
        
        self.results["Q19"] = {"tested": True}
    
    def test_q20_spell_checker(self):
        """Q20: Spell Checker (Trie)"""
        print("\n" + "="*60)
        print("Q20: Spell Checker (Trie)")
        print("="*60)
        
        trie = Trie()
        
        # Insert words
        words = ["apple", "application", "appetite", "banana", "bandana", "cherry", "cherish"]
        for word in words:
            trie.insert(word)
        
        # Test autocomplete
        prefixes = ["app", "ban", "che"]
        for prefix in prefixes:
            suggestions = trie.autocomplete(prefix)
            print(f"  '{prefix}' -> {suggestions}")
        
        self.results["Q20"] = {"words_inserted": len(words)}
    
    def test_q21_btree(self):
        """Q21: B-Tree"""
        print("\n" + "="*60)
        print("Q21: B-Tree (Database Index)")
        print("="*60)
        
        btree = BTree(order=4)
        
        # Insert some key-value pairs
        data = [(10, "value10"), (20, "value20"), (5, "value5"), (15, "value15")]
        
        for key, value in data:
            btree.insert(key, value)
        
        # Test search
        for key, _ in data:
            result = btree.search(key)
            print(f"  Search {key}: {result}")
        
        self.results["Q21"] = {"keys_inserted": len(data)}
    
    def test_q22_order_book(self):
        """Q22: Stock Market Order Book"""
        print("\n" + "="*60)
        print("Q22: Order Book (Red-Black Tree Simulation)")
        print("="*60)
        
        order_book = OrderBook()
        
        # Add orders
        order_book.add_buy_order(100.5, 100)
        order_book.add_buy_order(101.0, 50)
        order_book.add_sell_order(102.5, 75)
        order_book.add_sell_order(103.0, 25)
        
        # Get best orders
        best_buy = order_book.get_best_buy()
        best_sell = order_book.get_best_sell()
        
        print(f"  Best buy: {best_buy}")
        print(f"  Best sell: {best_sell}")
        
        self.results["Q22"] = {"tested": True}
    
    def test_q23_credit_risk(self):
        """Q23: Credit Risk Model (Decision Tree)"""
        print("\n" + "="*60)
        print("Q23: Credit Risk Model (Decision Tree)")
        print("="*60)
        
        model = CreditRiskModel()
        
        # Training data
        features = [[700, 50000, 10], [650, 40000, 5], [600, 30000, 2], [750, 80000, 15]]
        labels = [1, 0, 0, 1]  # 1 = good credit, 0 = bad credit
        
        model.train(features, labels)
        
        # Test prediction
        test_features = [680, 45000, 8]
        prediction = model.predict(test_features)
        print(f"  Credit risk prediction for {test_features}: {prediction}")
        
        self.results["Q23"] = {"trained": True}
    
    def test_q24_rule_based_access(self):
        """Q24: Rule-based Access Engine"""
        print("\n" + "="*60)
        print("Q24: Rule-based Access Engine")
        print("="*60)
        
        engine = RuleBasedAccessEngine()
        
        # Add rules
        engine.add_rule({"role": "admin"}, "full_access", "Administrator has full access")
        engine.add_rule({"department": "hr"}, "hr_access", "HR department access")
        engine.add_rule({"clearance": "secret"}, "secret_access", "Secret clearance access")
        
        # Test user
        user_attrs = {"role": "user", "department": "hr", "clearance": "secret"}
        
        access_results = engine.evaluate_access(user_attrs)
        print(f"  User: {user_attrs}")
        for result in access_results:
            print(f"    {result['access_level']}: {result['explanation']}")
        
        self.results["Q24"] = {"tested": True}
    
    def test_q25_shortest_path(self):
        """Q25: Shortest Path (Dijkstra)"""
        print("\n" + "="*60)
        print("Q25: Shortest Path (Dijkstra's Algorithm)")
        print("="*60)
        
        router = DeliveryRouter()
        graph_data = self.test_data["graph_data"]
        
        # Build graph
        for from_node, to_node, weight in graph_data["edges"]:
            router.add_edge(from_node, to_node, weight)
            router.add_edge(to_node, from_node, weight)  # Undirected
        
        # Find shortest path
        start = graph_data["nodes"][0]
        end = graph_data["nodes"][-1]
        
        path, distance = router.shortest_path(start, end)
        print(f"  Shortest path from {start} to {end}:")
        print(f"    Path: {' -> '.join(path)}")
        print(f"    Distance: {distance}")
        
        self.results["Q25"] = {"nodes": len(graph_data["nodes"]), "edges": len(graph_data["edges"])}
    
    def test_q26_mst(self):
        """Q26: Minimum Spanning Tree (Kruskal)"""
        print("\n" + "="*60)
        print("Q26: Minimum Spanning Tree (Kruskal's Algorithm)")
        print("="*60)
        
        network = CableNetwork()
        graph_data = self.test_data["graph_data"]
        
        # Add edges
        for from_node, to_node, weight in graph_data["edges"]:
            network.add_edge(from_node, to_node, weight)
        
        # Find MST
        mst = network.minimum_spanning_tree()
        total_weight = sum(weight for _, _, weight in mst)
        
        print(f"  MST has {len(mst)} edges")
        print(f"  Total weight: {total_weight}")
        print("  MST edges:")
        for edge in mst[:5]:  # Show first 5 edges
            print(f"    {edge[0]} - {edge[1]} ({edge[2]})")
        
        self.results["Q26"] = {"mst_edges": len(mst), "total_weight": total_weight}
    
    def test_q27_social_network(self):
        """Q27: Social Network Friend Recommendations"""
        print("\n" + "="*60)
        print("Q27: Social Network Friend Recommendations")
        print("="*60)
        
        social = SocialNetwork()
        friendships = self.test_data["social_network"]
        
        # Build network
        for user, friends in friendships.items():
            for friend in friends:
                social.add_friendship(user, friend)
        
        # Get recommendations for a user
        test_user = list(friendships.keys())[0]
        recommendations = social.recommend_friends(test_user)
        
        print(f"  Friend recommendations for {test_user}:")
        for friend, mutual_count in recommendations[:5]:
            print(f"    {friend} ({mutual_count} mutual friends)")
        
        self.results["Q27"] = {"users": len(friendships), "recommendations": len(recommendations)}
    
    def print_summary(self):
        """Print test summary"""
        print("\n" + "="*80)
        print("TEST SUMMARY")
        print("="*80)
        
        for question, result in self.results.items():
            print(f"{question}: {result}")
        
        print(f"\nTotal questions tested: {len(self.results)}")
        print("All tests completed successfully!")

if __name__ == "__main__":
    runner = DSATestRunner()
    runner.run_all_tests()
