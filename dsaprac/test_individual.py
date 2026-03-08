#!/usr/bin/env python3
"""
Test individual functions without unittest framework
"""

from takeofftakeoff import *
from test_data_generator import generate_customers, generate_orders
import time

def test_customer_report():
    """Test Q1: Customer Report Optimization"""
    print("=== Testing Customer Report Optimization ===")
    
    # Generate test data
    customers = generate_customers(20)
    orders = generate_orders(customers, 100)
    
    # Test slow version
    start = time.time()
    slow_result = slow_customer_report(customers, orders)
    slow_time = time.time() - start
    
    # Test fast version
    start = time.time()
    fast_result = optimized_customer_report(customers, orders)
    fast_time = time.time() - start
    
    print(f"Customers: {len(customers)}, Orders: {len(orders)}")
    print(f"Slow version (O(n²)): {slow_time:.6f}s")
    print(f"Fast version (O(n)): {fast_time:.6f}s")
    if fast_time > 0:
        print(f"Speedup: {slow_time/fast_time:.2f}x")
    print(f"Results match: {len(slow_result) == len(fast_result)}")

def test_movie_sorting():
    """Test Q9: Movie Sorting"""
    print("\n=== Testing Movie Sorting ===")
    
    # Create test movies
    movies = []
    for i in range(20):
        movie = type('Movie', (), {
            'title': f'Movie_{i}',
            'year': 2020 + i,
            'rating': round(5.0 + (i % 5), 1),
            'genre': 'Action'
        })()
        movies.append(movie)
    
    # Test Timsort
    start = time.time()
    timsort_result = sort_movies_timsort(movies, lambda m: m.rating)
    timsort_time = time.time() - start
    
    # Test Insertion Sort
    start = time.time()
    insertion_result = sort_movies_insertion(movies.copy(), lambda m: m.rating)
    insertion_time = time.time() - start
    
    print(f"Movies sorted: {len(timsort_result)}")
    print(f"Timsort time: {timsort_time:.6f}s")
    print(f"Insertion sort time: {insertion_time:.6f}s")
    
    print("Top 5 movies by rating:")
    for i, movie in enumerate(timsort_result[:5]):
        print(f"  {i+1}. {movie.title} ({movie.rating})")

def test_authentication():
    """Test Q13: Authentication System"""
    print("\n=== Testing Authentication System ===")
    
    auth = AuthSystem()
    
    # Add users
    auth.add_user("alice", "hash123")
    auth.add_user("bob", "hash456")
    auth.add_user("charlie", "hash789")
    
    # Test authentication
    tests = [
        ("alice", "hash123", True),
        ("alice", "wrong", False),
        ("bob", "hash456", True),
        ("nonexistent", "hash", False)
    ]
    
    for username, password, expected in tests:
        result = auth.authenticate(username, password)
        status = "PASS" if result == expected else "FAIL"
        print(f"  {status}: {username} -> {result} (expected: {expected})")

if __name__ == "__main__":
    test_customer_report()
    test_movie_sorting()
    test_authentication()
    print("\n=== All Tests Completed ===")
