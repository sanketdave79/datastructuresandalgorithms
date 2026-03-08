#!/usr/bin/env python3
"""
Usage Examples for Ready-to-Use DSA Functions
Copy and paste these examples to use immediately
"""

from ready_to_use import dsa

# ==================== IMMEDIATE USAGE EXAMPLES ====================

# Example 1: Customer Report Optimization
print("=== Customer Report Optimization ===")
slow_result, fast_result = dsa.customer_report_optimization()
print(f"Slow version found {len(slow_result)} customer-order relationships")
print(f"Fast version found {len(fast_result)} customer-order relationships")

# Example 2: Log Analyzer
print("\n=== Log File Analyzer ===")
array_time, linked_time = dsa.log_analyzer_demo()
print(f"Array vs Linked List performance comparison completed")

# Example 3: Music Queue
print("\n=== Music Queue ===")
array_time, linked_time, array_access, linked_access = dsa.music_queue_demo()
print(f"Array vs Linked List performance comparison completed")

# Example 4: Movie Sorting
print("\n=== Movie Sorting ===")
timsort_result, insertion_result = dsa.movie_sorting_demo()
print(f"Top movie: {timsort_result[0].title} with rating {timsort_result[0].rating}")

# Example 5: Authentication System
print("\n=== Authentication System ===")
auth = dsa.authentication_demo()
print("Try logging in:")
print(f"  Admin login: {auth.authenticate('admin', 'admin_hash')}")
print(f"  Wrong password: {auth.authenticate('admin', 'wrong')}")

# Example 6: LRU Cache
print("\n=== LRU Cache ===")
cache = dsa.lru_cache_demo()
print("Cache operations:")
cache.put("new_key", "new_value")
print(f"  Added new_key, cache size: {len(cache.cache)}")
print(f"  Retrieved new_key: {cache.get('new_key')}")

# Example 7: Browser Navigation
print("\n=== Browser Navigation ===")
browser = dsa.browser_navigation_demo()
print("Navigate to new site:")
browser.visit("linkedin.com")
print(f"  Current page: {browser.current_page}")
print(f"  Back to: {browser.back()}")

# Example 8: Print Server
print("\n=== Print Server ===")
server_result = dsa.print_server_demo()
print(f"  Jobs remaining: {len(dsa.print_server.queue)}")
if not dsa.print_server.is_empty():
    print(f"  Next job: {dsa.print_server.process_job()}")

# Example 9: Autocomplete
print("\n=== Autocomplete ===")
auto = dsa.autocomplete_demo()
suggestions = auto.autocomplete("app")
print(f"  'app' suggestions: {suggestions[:5]}")

# Example 10: High Frequency Trading
print("\n=== Trading Price Book ===")
trading = dsa.trading_demo()
prices_100_200 = trading.get_prices_in_range(100, 200)
print(f"  Prices between $100-$200: {len(prices_100_200)}")
if prices_100_200:
    print(f"  Lowest price: ${min(prices_100_200)}")
    print(f"  Highest price: ${max(prices_100_200)}")

# Example 11: Image Processing
print("\n=== Image Processing ===")
image = dsa.image_processing_demo()
print("  2D to 1D conversions:")
from takeofftakeoff import pixel_index_2d_to_1d
print(f"    (50, 75) -> {pixel_index_2d_to_1d(50, 75, 100)}")
print(f"    (25, 30) -> {pixel_index_2d_to_1d(25, 30, 100)}")

# Example 12: Shortest Path
print("\n=== Shortest Path ===")
router = dsa.shortest_path_demo()
start, end = dsa.nodes[0], dsa.nodes[-1]
try:
    path, distance = router.shortest_path(start, end)
    print(f"  Shortest path from {start} to {end}: {distance} units")
    print(f"  Route: {' -> '.join(path)}")
except:
    print(f"  No path found from {start} to {end}")

# Example 11: Social Network
print("\n=== Social Network ===")
social_result = dsa.social_network_demo()
user = dsa.nodes[0]
recommendations = dsa.social_network.recommend_friends(user)
print(f"  Friend recommendations for {user}:")
for friend, mutual_count in recommendations[:3]:
    print(f"    {friend} ({mutual_count} mutual friends)")

# Example 12: JSON Parser
print("\n=== JSON Parser ===")
json_data = dsa.json_parser_demo()
print(f"  Parsed user name: {json_data['user']['name']}")
print(f"  User hobbies: {json_data['user']['hobbies']}")

# Example 13: Spell Checker
print("\n=== Spell Checker ===")
spell = dsa.spell_checker_demo()
prefixes = ["app", "ban", "che", "com"]
for prefix in prefixes:
    words = spell.autocomplete(prefix)
    print(f"  '{prefix}': {words}")

# Example 14: Minimum Spanning Tree
print("\n=== Minimum Spanning Tree ===")
mst = dsa.mst_demo()
total_weight = sum(weight for _, _, weight in mst)
print(f"  MST connects {len(dsa.nodes)} nodes with {len(mst)} edges")
print(f"  Total weight: {total_weight}")

# Example 15: Fraud Detection
print("\n=== Fraud Detection ===")
naive_fraud, optimized_fraud = dsa.fraud_detection_naive()
print(f"  Analyzed {len(dsa.orders)} orders")
print(f"  Found {len(naive_fraud)} suspicious pairs (naive)")
print(f"  Found {len(optimized_fraud)} suspicious pairs (optimized)")
if naive_fraud:
    print(f"  First suspicious pair: Order {naive_fraud[0][0].customer_id} & Order {naive_fraud[0][1].customer_id}")

# ==================== CUSTOM DATA EXAMPLES ====================

print("\n" + "="*60)
print("CUSTOM DATA EXAMPLES")
print("="*60)

# Example: Use your own customer data
print("\n=== Custom Customer Data ===")
from takeofftakeoff import optimized_customer_report

# Create your own customers and orders
my_customers = [
    type('Customer', (), {'id': 1, 'name': 'Alice'})(),
    type('Customer', (), {'id': 2, 'name': 'Bob'})(),
    type('Customer', (), {'id': 3, 'name': 'Charlie'})()
]

my_orders = [
    type('Order', (), {'customer_id': 1, 'card': 'card001', 'postcode': '12345', 'amount': 100.0})(),
    type('Order', (), {'customer_id': 2, 'card': 'card002', 'postcode': '67890', 'amount': 200.0})(),
    type('Order', (), {'customer_id': 1, 'card': 'card001', 'postcode': '12345', 'amount': 150.0})()
]

# Use the optimized function
my_result = optimized_customer_report(my_customers, my_orders)
print(f"Custom result: {len(my_result)} customers with orders")
for customer, orders in my_result:
    print(f"  Customer {customer.name}: {len(orders)} orders")

# Example: Use your own movie data
print("\n=== Custom Movie Data ===")
from takeofftakeoff import sort_movies_timsort

my_movies = [
    type('Movie', (), {'title': 'Inception', 'year': 2010, 'rating': 8.8, 'genre': 'Sci-Fi'})(),
    type('Movie', (), {'title': 'The Matrix', 'year': 1999, 'rating': 8.7, 'genre': 'Sci-Fi'})(),
    type('Movie', (), {'title': 'Interstellar', 'year': 2014, 'rating': 8.6, 'genre': 'Sci-Fi'})()
]

sorted_movies = sort_movies_timsort(my_movies, lambda m: m.rating)
print("Movies by rating:")
for i, movie in enumerate(sorted_movies):
    print(f"  {i+1}. {movie.title} ({movie.rating})")

# Example: Use your own authentication data
print("\n=== Custom Authentication ===")
from takeofftakeoff import AuthSystem

my_auth = AuthSystem()
my_auth.add_user("john", "password123")
my_auth.add_user("jane", "secure456")

print("Authentication tests:")
print(f"  John valid: {my_auth.authenticate('john', 'password123')}")
print(f"  John invalid: {my_auth.authenticate('john', 'wrong')}")
print(f"  Jane valid: {my_auth.authenticate('jane', 'secure456')}")

print("\n" + "="*60)
print("ALL EXAMPLES COMPLETED!")
print("You can now use any DSA function with your own data.")
print("="*60)
