# Comprehensive test suite for optimized doubly linked list
# Performance testing for n = 1000, 10000, 100000, 1000000

import time
import random
import sys
from doublylinkedlistfast import DoublyLinkedListOptimized

class PerformanceTester:
    def __init__(self):
        self.results = {}
    
    def measure_time(self, func, *args, **kwargs):
        """Measure execution time of a function"""
        start = time.perf_counter()
        result = func(*args, **kwargs)
        end = time.perf_counter()
        return result, (end - start) * 1000  # Return time in milliseconds
    
    def test_insertion_performance(self, n):
        """Test insertion performance for n elements"""
        print(f"\n=== Testing Insertion Performance (n={n}) ===")
        
        dll = DoublyLinkedListOptimized()
        data = list(range(n))
        
        # Test head insertion
        _, head_time = self.measure_time(self._insert_at_head, dll, data)
        print(f"Head insertion time: {head_time:.2f} ms")
        
        # Clear and test tail insertion
        dll = DoublyLinkedListOptimized()
        _, tail_time = self.measure_time(self._insert_at_tail, dll, data)
        print(f"Tail insertion time: {tail_time:.2f} ms")
        
        return {'head_insertion': head_time, 'tail_insertion': tail_time}
    
    def _insert_at_head(self, dll, data):
        """Helper for head insertion"""
        for item in data:
            dll.insert_at_head(item)
    
    def _insert_at_tail(self, dll, data):
        """Helper for tail insertion"""
        for item in data:
            dll.insert_at_tail(item)
    
    def test_search_performance(self, n):
        """Test search performance"""
        print(f"\n=== Testing Search Performance (n={n}) ===")
        
        dll = DoublyLinkedListOptimized()
        data = list(range(n))
        
        # Insert data
        for item in data:
            dll.insert_at_tail(item)
        
        # Test search for existing elements
        search_items = [0, n//2, n-1, n//4, 3*n//4]
        total_time = 0
        
        for item in search_items:
            _, search_time = self.measure_time(dll.find_node, item)
            total_time += search_time
        
        avg_search_time = total_time / len(search_items)
        print(f"Average search time: {avg_search_time:.4f} ms")
        
        # Test search for non-existing element
        _, non_existing_time = self.measure_time(dll.find_node, -1)
        print(f"Non-existing search time: {non_existing_time:.4f} ms")
        
        return {'avg_search': avg_search_time, 'non_existing_search': non_existing_time}
    
    def test_deletion_performance(self, n):
        """Test deletion performance"""
        print(f"\n=== Testing Deletion Performance (n={n}) ===")
        
        dll = DoublyLinkedListOptimized()
        data = list(range(n))
        
        # Insert data
        for item in data:
            dll.insert_at_tail(item)
        
        # Test head deletion
        _, head_delete_time = self.measure_time(self._delete_from_head, dll, n//10)
        print(f"Head deletion time ({n//10} deletions): {head_delete_time:.2f} ms")
        
        # Test tail deletion
        _, tail_delete_time = self.measure_time(self._delete_from_tail, dll, n//10)
        print(f"Tail deletion time ({n//10} deletions): {tail_delete_time:.2f} ms")
        
        # Test value deletion
        _, value_delete_time = self.measure_time(self._delete_values, dll, list(range(n//10, n//5)))
        print(f"Value deletion time ({n//10} deletions): {value_delete_time:.2f} ms")
        
        return {
            'head_deletion': head_delete_time,
            'tail_deletion': tail_delete_time,
            'value_deletion': value_delete_time
        }
    
    def _delete_from_head(self, dll, count):
        """Helper for head deletion"""
        for _ in range(count):
            dll.delete_at_head()
    
    def _delete_from_tail(self, dll, count):
        """Helper for tail deletion"""
        for _ in range(count):
            dll.delete_at_tail()
    
    def _delete_values(self, dll, values):
        """Helper for value deletion"""
        for value in values:
            dll.delete_value(value)
    
    def test_traversal_performance(self, n):
        """Test traversal performance"""
        print(f"\n=== Testing Traversal Performance (n={n}) ===")
        
        dll = DoublyLinkedListOptimized()
        data = list(range(n))
        
        # Insert data
        for item in data:
            dll.insert_at_tail(item)
        
        # Test forward traversal
        _, forward_time = self.measure_time(dll.traverse_forward)
        print(f"Forward traversal time: {forward_time:.2f} ms")
        
        # Test backward traversal
        _, backward_time = self.measure_time(dll.traverse_backward)
        print(f"Backward traversal time: {backward_time:.2f} ms")
        
        return {'forward_traversal': forward_time, 'backward_traversal': backward_time}
    
    def test_collision_handling(self, n):
        """Test collision handling with duplicates"""
        print(f"\n=== Testing Collision Handling (n={n}) ===")
        
        dll = DoublyLinkedListOptimized()
        
        # Insert many duplicates
        duplicate_values = [1, 2, 3] * (n // 3)
        
        _, insertion_time = self.measure_time(self._insert_at_tail, dll, duplicate_values)
        print(f"Duplicate insertion time: {insertion_time:.2f} ms")
        
        # Test search with collisions
        _, search_collision_time = self.measure_time(dll.find_node, 2)
        print(f"Search with collisions time: {search_collision_time:.4f} ms")
        
        # Test deletion with collisions
        _, deletion_collision_time = self.measure_time(self._delete_values, dll, [1, 2, 3])
        print(f"Deletion with collisions time: {deletion_collision_time:.2f} ms")
        
        return {
            'duplicate_insertion': insertion_time,
            'search_collision': search_collision_time,
            'deletion_collision': deletion_collision_time
        }
    
    def run_comprehensive_test(self, n):
        """Run all tests for given n"""
        print(f"\n{'='*50}")
        print(f"COMPREHENSIVE TEST FOR n = {n}")
        print(f"{'='*50}")
        
        results = {}
        
        # Run all tests
        results['insertion'] = self.test_insertion_performance(n)
        results['search'] = self.test_search_performance(n)
        results['deletion'] = self.test_deletion_performance(n)
        results['traversal'] = self.test_traversal_performance(n)
        results['collision'] = self.test_collision_handling(n)
        
        self.results[n] = results
        return results
    
    def print_summary(self):
        """Print performance summary"""
        print(f"\n{'='*60}")
        print("PERFORMANCE SUMMARY")
        print(f"{'='*60}")
        
        for n, results in self.results.items():
            print(f"\nResults for n = {n}:")
            print(f"  Head Insertion: {results['insertion']['head_insertion']:.2f} ms")
            print(f"  Tail Insertion: {results['insertion']['tail_insertion']:.2f} ms")
            print(f"  Average Search: {results['search']['avg_search']:.4f} ms")
            print(f"  Forward Traversal: {results['traversal']['forward_traversal']:.2f} ms")
            print(f"  Backward Traversal: {results['traversal']['backward_traversal']:.2f} ms")

def run_basic_functionality_tests():
    """Run basic functionality tests"""
    print("=== Basic Functionality Tests ===")
    
    dll = DoublyLinkedListOptimized()
    
    # Test empty list
    assert dll.is_empty() == True
    assert dll.get_size() == 0
    
    # Test insertions
    dll.insert_at_head(10)
    dll.insert_at_tail(20)
    dll.insert_at_head(5)
    
    assert dll.get_size() == 3
    assert dll.is_empty() == False
    
    # Test search
    node = dll.find_node(10)
    assert node is not None
    assert node.data == 10
    
    # Test deletions
    dll.delete_value(10)
    assert dll.find_node(10) is None
    assert dll.get_size() == 2
    
    dll.delete_at_head()
    dll.delete_at_tail()
    assert dll.is_empty() == True
    
    print("All basic functionality tests passed!")

def main():
    """Main test runner"""
    print("Optimized Doubly Linked List Test Suite")
    print("=" * 50)
    
    # Run basic functionality tests
    run_basic_functionality_tests()
    
    # Performance testing for different sizes
    tester = PerformanceTester()
    test_sizes = [1000, 10000, 100000, 1000000]
    
    try:
        for size in test_sizes:
            tester.run_comprehensive_test(size)
            
            # Print memory usage info
            if size >= 100000:
                print(f"\nMemory usage for n={size}:")
                print(f"  Note: Python process memory includes overhead")
                print(f"  Estimated node memory: ~{size * 56} bytes")
    
    except MemoryError:
        print(f"Memory error encountered. Stopping tests.")
        tester.print_summary()
        return
    
    # Print final summary
    tester.print_summary()
    
    print(f"\n{'='*60}")
    print("BIG O ANALYSIS:")
    print("  Insertion (head/tail): O(1) best, O(1) worst")
    print("  Deletion (head/tail): O(1) best, O(1) worst") 
    print("  Search (with hash map): O(1) best, O(k) worst (k = collisions)")
    print("  Traversal: O(n) best, O(n) worst")
    print("  Size check: O(1) best, O(1) worst")
    print("  Empty check: O(1) best, O(1) worst")
    print(f"{'='*60}")

if __name__ == "__main__":
    main()
