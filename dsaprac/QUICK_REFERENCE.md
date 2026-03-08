# DSA Functions - Quick Reference Guide

## 🚀 Ready to Use Immediately

All functions are pre-loaded with test data. Just import and call:

```python
from ready_to_use import dsa

# Any function is ready to use:
dsa.customer_report_optimization()    # Q1: Customer reports
dsa.movie_sorting_demo()            # Q9: Movie sorting
dsa.authentication_demo()           # Q13: User authentication
dsa.lru_cache_demo()               # Q14: Cache operations
# ... and more!
```

## 📋 Complete Function List

### **Working Functions (Ready to Use)**

| Question | Function | Data Type | Use Case |
|----------|----------|-----------|----------|
| Q1 | `customer_report_optimization()` | Customers, Orders | O(n²) vs O(n) comparison |
| Q2 | `fraud_detection_naive()` | Orders | Detect suspicious order pairs |
| Q3 | `log_analyzer_demo()` | Log entries | Array vs Linked List performance |
| Q4 | `image_processing_demo()` | Coordinates, Matrices | 2D to 1D indexing, sparse matrices |
| Q5 | `music_queue_demo()` | Songs | Array vs Linked List queue operations |
| Q12 | `spatial_index_demo()` | Coordinates | Quadtree spatial indexing |
| Q13 | `authentication_demo()` | Users, Passwords | Hash table authentication |
| Q14 | `lru_cache_demo()` | Key-value pairs | Least Recently Used cache |
| Q15 | `file_system_demo()` | Files, Folders | Recursive folder size calculation |
| Q16 | `json_parser_demo()` | JSON data | Recursive JSON parsing |
| Q17 | `sudoku_solver_demo()` | Sudoku board | Backtracking puzzle solver |
| Q18 | `access_control_demo()` | Access rules | Backtracking policy engine |
| Q19 | `directory_tree_demo()` | Directories | Tree traversal display |
| Q20 | `spell_checker_demo()` | Dictionary words | Trie-based spell checking |
| Q21 | `btree_demo()` | Keys, Values | B-Tree database indexing |
| Q22 | `order_book_demo()` | Buy/Sell orders | Red-Black tree order book |
| Q23 | `credit_risk_demo()` | Customer data | Decision tree risk assessment |
| Q24 | `rule_based_access_demo()` | Access policies | Decision tree access control |
| Q25 | `shortest_path_demo()` | Graph nodes/edges | Dijkstra's shortest path |
| Q26 | `mst_demo()` | Graph nodes/edges | Kruskal's MST algorithm |
| Q27 | `social_network_demo()` | Social graph | Friend recommendations |

### **Complex Implementations** (Require setup)
- Q3: Log Analyzer (Linked List)
- Q5: Music Queue (Array vs Linked List)
- Q12: Spatial Index (Quadtree)
- Q15: File System (Recursion)
- Q17: Sudoku Solver (Backtracking)
- Q18: Access Control (Backtracking)
- Q19: Directory Tree (Tree Traversal)
- Q21: B-Tree (Database Index)
- Q22: Order Book (Red-Black Tree)
- Q23: Credit Risk (Decision Tree)
- Q24: Rule-based Access (Decision Tree)

## 🔥 Quick Usage Examples

### Log Analyzer
```python
# Compare array vs linked list performance
array_time, linked_time = dsa.log_analyzer_demo()
print(f"Array: {array_time:.6f}s, Linked List: {linked_time:.6f}s")
```

### Music Queue
```python
# Compare array vs linked list queue performance
array_time, linked_time, array_access, linked_access = dsa.music_queue_demo()
print(f"Array insert: {array_time:.6f}s, Access: {array_access:.6f}s")
print(f"Linked insert: {linked_time:.6f}s, Access: {linked_access:.6f}s")
```

### Customer Report Optimization
```python
# Compare O(n²) vs O(n) performance
slow_result, fast_result = dsa.customer_report_optimization()
print(f"Found {len(fast_result)} customer-order relationships")
```

### Movie Sorting
```python
# Sort movies by rating
timsort_result, insertion_result = dsa.movie_sorting_demo()
top_movie = timsort_result[0]
print(f"Top movie: {top_movie.title} ({top_movie.rating})")
```

### Authentication
```python
# Test user login
auth = dsa.authentication_demo()
if auth.authenticate("admin", "admin_hash"):
    print("Login successful!")
```

### LRU Cache
```python
# Cache operations
cache = dsa.lru_cache_demo()
cache.put("user_data", {"name": "John", "age": 30})
data = cache.get("user_data")
print(data)  # {"name": "John", "age": 30}
```

### Browser Navigation
```python
# Web browser simulation
browser = dsa.browser_navigation_demo()
browser.visit("github.com")
print(f"Current page: {browser.current_page}")
print(f"Back to: {browser.back()}")
```

### Autocomplete
```python
# Search suggestions
auto = dsa.autocomplete_demo()
suggestions = auto.autocomplete("app")
print(f"Suggestions: {suggestions[:5]}")
```

### Shortest Path
```python
# Find shortest route
router = dsa.shortest_path_demo()
path, distance = router.shortest_path("Node_0", "Node_9")
print(f"Route: {' -> '.join(path)}")
print(f"Distance: {distance}")
```

## 🎯 Use Your Own Data

### Custom Customer Data
```python
from takeofftakeoff import optimized_customer_report

# Your data
customers = [Customer(id=1, name="Alice"), Customer(id=2, name="Bob")]
orders = [Order(customer_id=1, amount=100.0), Order(customer_id=2, amount=200.0)]

# Use the function
result = optimized_customer_report(customers, orders)
```

### Custom Authentication
```python
from takeofftakeoff import AuthSystem

# Your auth system
auth = AuthSystem()
auth.add_user("your_user", "your_password_hash")

# Test login
if auth.authenticate("your_user", "your_password_hash"):
    print("Access granted!")
```

### Custom Sorting
```python
from takeofftakeoff import sort_movies_timsort

# Your movies
movies = [Movie(title="Your Movie", rating=8.5, year=2024)]

# Sort by any criteria
sorted_movies = sort_movies_timsort(movies, lambda m: m.rating)
```

## 📊 Performance Comparisons

### Sorting Algorithms
```python
import time

# Test with your data
data = your_large_dataset

# Timsort (Python's built-in)
start = time.time()
result1 = sort_movies_timsort(data, key_function)
timsort_time = time.time() - start

# Insertion Sort
start = time.time()
result2 = sort_movies_insertion(data, key_function)
insertion_time = time.time() - start

print(f"Timsort: {timsort_time:.6f}s")
print(f"Insertion Sort: {insertion_time:.6f}s")
print(f"Speedup: {insertion_time/timsort_time:.2f}x")
```

### Data Structure Operations
```python
# Compare array vs linked list performance
import time

# Array operations
array_queue = ArrayQueue()
start = time.time()
for i in range(1000):
    array_queue.insert_at(0, f"item_{i}")
array_time = time.time() - start

# Linked list operations
linked_queue = LinkedListQueue()
start = time.time()
for i in range(1000):
    linked_queue.insert_at(0, f"item_{i}")
linked_time = time.time() - start

print(f"Array time: {array_time:.6f}s")
print(f"Linked list time: {linked_time:.6f}s")
```

## 🛠️ Available Data Structures

### Pre-loaded Data
```python
# Access any pre-loaded data
print(f"Customers: {len(dsa.customers)}")
print(f"Orders: {len(dsa.orders)}")
print(f"Movies: {len(dsa.movies)}")
print(f"Songs: {len(dsa.songs)}")
print(f"Trade prices: {len(dsa.trade_prices)}")
print(f"Words: {len(dsa.words)}")
print(f"Graph nodes: {len(dsa.nodes)}")
print(f"Graph edges: {len(dsa.edges)}")
```

### Data Structure Objects
```python
# Access initialized data structures
print(dsa.auth_system.users)           # Authentication users
print(dsa.lru_cache.cache)             # LRU cache contents
print(dsa.price_book.prices)           # Trading prices
print(dsa.autocomplete.words)          # Autocomplete dictionary
print(dsa.spell_checker.root)          # Trie root node
```

## 🎮 Interactive Testing

### Try Functions in Python Console
```python
>>> from ready_to_use import dsa
>>> dsa.authentication_demo()
=== Q13: Authentication System ===
Admin login: True
Admin wrong password: False
Non-existent user: False
Try logging in:
  Admin login: True
  Wrong password: False
<AuthSystem object at 0x...>

>>> dsa.auth_system.authenticate("admin", "admin_hash")
True
```

### Experiment with Different Data
```python
# Test with different parameters
from takeofftakeoff import pixel_index_2d_to_1d

# Convert different coordinates
print(pixel_index_2d_to_1d(10, 20, 100))  # 1020
print(pixel_index_2d_to_1d(50, 75, 200))  # 10075
print(pixel_index_2d_to_1d(0, 0, 50))     # 0
```

## 📚 Learning Resources

### Time Complexity Reference
- **O(1)** - Constant: Array access, hash table lookup
- **O(log n)** - Logarithmic: Binary search, balanced tree operations
- **O(n)** - Linear: Array traversal, hash table insertion
- **O(n log n)** - Linearithmic: Efficient sorting (Timsort, mergesort)
- **O(n²)** - Quadratic: Nested loops, naive sorting

### When to Use What
- **Arrays**: Fast random access, fixed size
- **Linked Lists**: Fast insertions/deletions, dynamic size
- **Hash Tables**: Fast lookups, key-value storage
- **Trees**: Ordered data, range queries
- **Graphs**: Networks, relationships, paths
- **Queues**: FIFO processing, task scheduling
- **Stacks**: LIFO processing, undo/redo

## 🚀 Next Steps

1. **Run the examples**: `python usage_examples.py`
2. **Test individual functions**: `dsa.function_name()`
3. **Use your own data**: Import functions and pass your data
4. **Compare performance**: Time different approaches
5. **Extend functionality**: Add your own DSA implementations

Happy coding! 🎉
