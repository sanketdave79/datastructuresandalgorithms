# DSA Questions Test Suite

This directory contains comprehensive test data and runners for all Data Structures and Algorithms (DSA) questions from your codebase.

## Files Overview

### Core Implementation Files
- **`takeofftakeoff.py`** - 27 DSA questions covering arrays, linked lists, trees, graphs, sorting, and more
- **`question2_avltree.py`** - Advanced fraud detection using AVL trees with detailed debugging output
- **`prospect.py`** - Additional DSA implementations and examples
- **`big_o_adviser.py`** - Big-O complexity advisor and benchmarking tools

### Test Data & Runners
- **`test_data_generator.py`** - Generates comprehensive test data for all question types
- **`simple_test_runner.py`** - **RECOMMENDED** - Simple test runner that works reliably
- **`run_all_tests.py`** - Comprehensive test runner (may have issues with some complex implementations)

## Quick Start

### Run the Simple Test Suite (Recommended)
```bash
cd "c:\Users\sanke\Downloads\dsaprac"
python simple_test_runner.py
```

This will test 15+ core DSA functions with real data and show PASS/FAIL results.

### Generate Test Data Only
```bash
python test_data_generator.py
```

This creates `test_data.pkl` with pre-generated test data for all question types.

## Questions Tested

### ✅ Working Tests (Simple Test Runner)
1. **Q1: Customer Report Optimization** - O(n²) vs O(n) comparison
2. **Q4: Image Processing** - 2D to 1D indexing, sparse matrices
3. **Q6: Undo/Redo System** - Doubly linked list implementation
4. **Q7: Browser Navigation** - Two-stack navigation system
5. **Q8: Print Server** - Queue with circular buffer
6. **Q9: Movie Sorting** - Timsort vs Insertion sort comparison
7. **Q10: High Frequency Trading** - Price book with range queries
8. **Q11: Autocomplete** - Binary search prefix matching
9. **Q13: Authentication System** - Hash table user management
10. **Q14: LRU Cache** - Least Recently Used cache implementation
11. **Q16: JSON Parser** - Recursive JSON parsing
12. **Q20: Spell Checker** - Trie-based autocomplete
13. **Q25: Shortest Path** - Dijkstra's algorithm
14. **Q26: Minimum Spanning Tree** - Kruskal's algorithm

### ⚠️ Complex Implementations
These require more setup or have debugging output:
- **Q2: Fraud Detection** (AVL Tree) - Use `question2_avltree.py` directly
- **Q3: Log Analyzer** (Linked List) - Partial implementation
- **Q5: Music Queue** (Array vs Linked List) - Partial implementation
- **Q12: Spatial Index** (Quadtree) - Complex spatial data
- **Q15: File System** (Recursion) - Complex nested structures
- **Q17: Sudoku Solver** (Backtracking) - Complex algorithm
- **Q18: Access Control** (Backtracking) - Complex rule engine
- **Q19: Directory Tree** (Tree Traversal) - Partial implementation
- **Q21: B-Tree** (Database Index) - Complex tree structure
- **Q22: Order Book** (Red-Black Tree) - Trading simulation
- **Q23: Credit Risk** (Decision Tree) - Machine learning
- **Q24: Rule-based Access** (Decision Tree) - Complex rules
- **Q27: Social Network** (Graph Traversal) - Friend recommendations

## Test Data Types

The test generator creates realistic data for each domain:

### Business Data
- **Customers**: ID, name, email
- **Orders**: Customer ID, card, postcode, amount
- **Movies**: Title, year, rating, genre
- **Songs**: Title, artist, duration
- **Trades**: Price, quantity, symbol

### Technical Data
- **Log Entries**: Timestamp, level, message
- **Coordinates**: Geographic points for spatial indexing
- **Words**: Autocomplete dictionary
- **Graph Data**: Nodes and edges for pathfinding
- **File System**: Nested folder structures
- **Sudoku Boards**: Partially filled puzzles

### Fraud Detection Data (Q2)
- **Normal Orders**: Random patterns
- **Suspicious Orders**: Repeated cards, addresses, emails for testing

## Running Individual Questions

### Example: Test Customer Report Optimization
```python
from takeofftakeoff import slow_customer_report, optimized_customer_report
from test_data_generator import generate_customers, generate_orders

# Generate test data
customers = generate_customers(50)
orders = generate_orders(customers, 200)

# Test both versions
slow_result = slow_customer_report(customers, orders)
fast_result = optimized_customer_report(customers, orders)

print(f"Slow version: {len(slow_result)} results")
print(f"Fast version: {len(fast_result)} results")
```

### Example: Test Fraud Detection (AVL Tree)
```python
from question2_avltree import FraudDetector, Order
import time

# Initialize detector
fd = FraudDetector(
    time_window_sec=3600,  # 1 hour window
    amount_tolerance_cents=500,  # ±$5
    threshold_amount_neighbors=3
)

# Create test orders
base_ts = int(time.time())
orders = [
    Order("o1", base_ts - 100, 10000, "cardA", "user@test.com", "192.168.1.1", "12345"),
    Order("o2", base_ts - 50, 10100, "cardA", "user2@test.com", "192.168.1.2", "12345"),  # Suspicious
    # ... more orders
]

# Process and detect fraud
for order in orders:
    result = fd.process_order(order)
    if result["suspicious"]:
        print(f"Suspicious {result['order_id']}: {result['reasons']}")
```

## Performance Testing

The test suite includes performance comparisons:

### Sorting Algorithms
```python
from takeofftakeoff import sort_movies_timsort, sort_movies_insertion
import time

movies = generate_movies(1000)

# Test Timsort (Python's built-in)
start = time.time()
timsort_result = sort_movies_timsort(movies, lambda m: m.rating)
timsort_time = time.time() - start

# Test Insertion Sort
start = time.time()
insertion_result = sort_movies_insertion(movies.copy(), lambda m: m.rating)
insertion_time = time.time() - start

print(f"Timsort: {timsort_time:.6f}s")
print(f"Insertion Sort: {insertion_time:.6f}s")
print(f"Speedup: {insertion_time/timsort_time:.2f}x")
```

### Data Structure Comparisons
```python
from takeofftakeoff import ArrayQueue, LinkedListQueue

# Test array vs linked list performance
array_queue = ArrayQueue()
linked_queue = LinkedListQueue()

# Measure insertion and access times
# ... timing code
```

## Troubleshooting

### Unicode Issues
If you see encoding errors, the simple test runner uses "PASS:" instead of checkmarks.

### Complex Implementations
Some implementations (AVL trees, B-trees) have extensive debug output. For production use, you may want to disable the print statements.

### Memory Issues
Large test datasets may cause memory issues. Reduce the data sizes in the generator if needed.

## Extending the Test Suite

### Adding New Test Data
```python
def generate_custom_data(n: int = 100):
    """Generate custom test data for new questions"""
    data = []
    for i in range(n):
        # Generate your custom data structure
        data.append(your_data_structure)
    return data
```

### Adding New Tests
```python
def test_new_question(self):
    """Test new DSA question"""
    print("\nNew Question")
    print("-" * 40)
    
    # Generate test data
    test_data = self.generate_custom_data(50)
    
    # Test your function
    result = your_function(test_data)
    
    print(f"PASS: Result: {result}")
```

## Learning Objectives

This test suite helps you understand:

1. **Time Complexity** - See O(n²) vs O(n) differences in practice
2. **Data Structure Trade-offs** - Arrays vs Linked Lists vs Trees
3. **Algorithm Selection** - When to use which sorting algorithm
4. **Real-world Applications** - Fraud detection, pathfinding, caching
5. **Performance Profiling** - Measure and compare implementation speeds

## Contributing

To add new questions or improve existing tests:

1. Add the implementation to the appropriate file
2. Create test data in `test_data_generator.py`
3. Add test methods to `simple_test_runner.py`
4. Update this README

Happy coding and learning! 🚀
