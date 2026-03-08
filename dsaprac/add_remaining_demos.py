#!/usr/bin/env python3
"""
Add remaining demos to ready_to_use.py
Q15, Q17, Q18, Q19, Q21, Q22, Q23, Q24
"""

# Read the current ready_to_use.py
with open('ready_to_use.py', 'r') as f:
    content = f.read()

# Add Q15: File System Demo
q15_demo = '''
    def file_system_demo(self):
        """Q15: File System - Recursive folder size calculation"""
        print("\\n=== Q15: File System (Recursion) ===")
        
        # Add some test files and folders
        self.file_system.add_folder("/documents", 0)
        self.file_system.add_folder("/documents/work", 0)
        self.file_system.add_folder("/documents/work/report.pdf", 5000)
        self.file_system.add_folder("/documents/personal", 0)
        self.file_system.add_folder("/documents/personal/resume.pdf", 2000)
        self.file_system.add_folder("/pictures", 0)
        self.file_system.add_folder("/pictures/vacation.jpg", 3000)
        
        # Calculate sizes
        docs_size = self.file_system.calculate_size("/documents")
        work_size = self.file_system.calculate_size("/documents/work")
        total_size = self.file_system.calculate_size("/")
        
        print(f"Documents folder size: {docs_size} bytes")
        print(f"Work folder size: {work_size} bytes")
        print(f"Total file system size: {total_size} bytes")
        
        return docs_size, total_size
'''

# Add Q17: Sudoku Solver Demo
q17_demo = '''
    def sudoku_solver_demo(self):
        """Q17: Sudoku Solver - Backtracking"""
        print("\\n=== Q17: Sudoku Solver (Backtracking) ===")
        
        # Create a partially solved Sudoku board
        test_board = [
            [5, 3, 0, 0, 7, 0, 0, 0, 0],
            [6, 0, 0, 1, 9, 5, 0, 0, 0],
            [0, 9, 8, 0, 0, 0, 0, 3],
            [8, 0, 0, 0, 6, 0, 0, 0],
            [4, 0, 0, 8, 0, 3, 0, 0],
            [0, 0, 0, 0, 2, 8, 0, 0],
            [0, 0, 2, 0, 0, 0, 6, 0],
            [0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0],
            [0, 0, 0, 0, 0, 0, 0, 0]
        ]
        
        print("Original board (0 = empty):")
        for row in test_board[:3]:
            print(f"  {row}")
        
        # Try to solve
        start = time.time()
        solved_board = self.sudoku_solver.solve([row[:] for row in test_board])
        solve_time = time.time() - start
        
        print(f"Solving time: {solve_time:.6f}s")
        if solved_board:
            print("Solved successfully!")
            print("First 3 rows of solution:")
            for row in solved_board[:3]:
                print(f"  {row}")
        else:
            print("No solution found")
        
        return solved_board is not None, solve_time
'''

# Add Q18: Access Control Demo
q18_demo = '''
    def access_control_demo(self):
        """Q18: Access Control - Backtracking rules engine"""
        print("\\n=== Q18: Access Control (Backtracking) ===")
        
        # Test access scenarios
        test_scenarios = [
            {"user": "alice", "department": "engineering", "role": "admin"},
            {"user": "bob", "department": "hr", "role": "employee"},
            {"user": "charlie", "department": "finance", "role": "manager"},
            {"user": "dave", "department": "it", "role": "contractor"}
        ]
        
        for scenario in test_scenarios:
            start = time.time()
            access_granted = self.rule_based_access.check_access(scenario)
            check_time = time.time() - start
            
            print(f"User {scenario['user']} ({scenario['department']}): {access_granted}")
            print(f"  Access check time: {check_time:.6f}s")
        
        return True
'''

# Add Q19: Directory Tree Demo
q19_demo = '''
    def directory_tree_demo(self):
        """Q19: Directory Tree - Tree traversal"""
        print("\\n=== Q19: Directory Tree (Tree Traversal) ===")
        
        # Build a sample directory structure
        self.directory_tree.add_node("root", False)
        self.directory_tree.add_node("documents", False, "root")
        self.directory_tree.add_node("work", False, "documents")
        self.directory_tree.add_node("report.pdf", True, "work")
        self.directory_tree.add_node("personal", False, "documents")
        self.directory_tree.add_node("resume.pdf", True, "personal")
        self.directory_tree.add_node("pictures", False, "root")
        self.directory_tree.add_node("vacation.jpg", True, "pictures")
        
        # Traverse and display
        print("Directory structure (pre-order traversal):")
        self.directory_tree.display_tree("root", 0)
        
        return True
'''

# Add Q21: B-Tree Demo
q21_demo = '''
    def btree_demo(self):
        """Q21: B-Tree - Database index simulation"""
        print("\\n=== Q21: B-Tree (Database Index) ===")
        
        # Test B-Tree operations
        test_keys = [50, 25, 75, 10, 90, 35, 60, 15, 80, 45, 70, 30, 95, 20, 85]
        test_values = [f"data_{key}" for key in test_keys]
        
        print(f"Inserting {len(test_keys)} keys into B-Tree:")
        for key, value in zip(test_keys, test_values):
            self.btree.insert(key, value)
        
        # Test searches
        search_keys = [25, 50, 99, 1, 100]
        print(f"\\nSearching for keys: {search_keys}")
        
        for key in search_keys:
            start = time.time()
            result = self.btree.search(key)
            search_time = time.time() - start
            print(f"  Key {key}: {result} (time: {search_time:.6f}s)")
        
        return True
'''

# Add Q22: Order Book Demo
q22_demo = '''
    def order_book_demo(self):
        """Q22: Order Book - Red-Black Tree simulation"""
        print("\\n=== Q22: Order Book (Red-Black Tree) ===")
        
        # Test order book operations
        print("Adding buy orders:")
        buy_prices = [100.5, 101.0, 99.5, 102.5]
        for price in buy_prices:
            quantity = 100 + (price * 10) % 50
            self.order_book.add_buy_order(price, quantity)
            print(f"  Buy: {quantity} @ ${price}")
        
        print("\\nAdding sell orders:")
        sell_prices = [103.0, 102.0, 104.5, 101.5]
        for price in sell_prices:
            quantity = 50 + (price * 5) % 30
            self.order_book.add_sell_order(price, quantity)
            print(f"  Sell: {quantity} @ ${price}")
        
        # Get best prices
        best_buy = self.order_book.get_best_buy()
        best_sell = self.order_book.get_best_sell()
        
        print(f"\\nBest buy price: ${best_buy[0]} (quantity: {best_buy[1]})")
        print(f"Best sell price: ${best_sell[0]} (quantity: {best_sell[1]})")
        
        return True
'''

# Add Q23: Credit Risk Demo
q23_demo = '''
    def credit_risk_demo(self):
        """Q23: Credit Risk - Decision Tree"""
        print("\\n=== Q23: Credit Risk (Decision Tree) ===")
        
        # Test credit risk assessment
        test_customers = [
            {"income": 75000, "debt": 5000, "age": 35, "name": "Alice"},
            {"income": 65000, "debt": 40000, "age": 45, "name": "Bob"},
            {"income": 60000, "debt": 30000, "age": 28, "name": "Charlie"},
            {"income": 120000, "debt": 10000, "age": 52, "name": "Diana"}
        ]
        
        print("Credit risk assessments:")
        for customer in test_customers:
            features = [customer["income"], customer["debt"], customer["age"]]
            risk_level = self.credit_risk_model.predict(features)
            risk_name = ["Low", "Medium", "High"][risk_level] if risk_level is not None else "Unknown"
            print(f"  {customer['name']}: {risk_name} risk")
        
        return True
'''

# Add Q24: Rule-based Access Demo
q24_demo = '''
    def rule_based_access_demo(self):
        """Q24: Rule-based Access - Decision Tree"""
        print("\\n=== Q24: Rule-based Access (Decision Tree) ===")
        
        # Test access scenarios
        test_scenarios = [
            {"user": "admin", "department": "all", "clearance": "top_secret"},
            {"user": "manager", "department": "engineering", "clearance": "secret"},
            {"user": "employee", "department": "engineering", "clearance": "confidential"},
            {"user": "contractor", "department": "engineering", "clearance": "public"}
        ]
        
        print("Access control decisions:")
        for scenario in test_scenarios:
            access_level = self.rule_based_access.evaluate_access(scenario)
            print(f"  {scenario['user']} in {scenario['department']}: {access_level}")
        
        return True
'''

# Find insertion points
insert_point = content.find('        return self.autocomplete')
if insert_point == -1:
    print("ERROR: Could not find insertion point in ready_to_use.py")
    exit(1)

# Insert all demos at the found location
new_content = content[:insert_point] + q15_demo + q17_demo + q18_demo + q19_demo + q21_demo + q22_demo + q23_demo + q24_demo + content[insert_point:]

# Write back to file
with open('ready_to_use.py', 'w') as f:
    f.write(new_content)

print("Successfully added all remaining demos to ready_to_use.py!")
print("Added: Q15, Q17, Q18, Q19, Q21, Q22, Q23, Q24")
