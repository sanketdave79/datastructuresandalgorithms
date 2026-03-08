# Example data for testing the optimized doubly linked list

def generate_sample_data():
    """Generate sample data for testing"""
    return {
        'small': [1, 2, 3, 4, 5],
        'medium': list(range(1, 101)),
        'large': list(range(1, 1001)),
        'duplicates': [1, 2, 2, 3, 3, 3, 4, 4, 4, 4],
        'random_small': [random.randint(1, 50) for _ in range(20)],
        'random_medium': [random.randint(1, 500) for _ in range(200)],
    }

def demo_operations():
    """Demonstrate basic operations"""
    print("=== DEMO: Basic Operations ===")
    
    from doublylinkedlistfast import DoublyLinkedListOptimized
    
    dll = DoublyLinkedListOptimized()
    
    # Insert operations
    dll.insert_at_head(10)
    dll.insert_at_tail(20)
    dll.insert_at_head(5)
    dll.insert_at_tail(30)
    
    # Traversal operations
    dll.traverse_forward()
    dll.traverse_backward()
    
    # Search operations
    dll.find_node(20)
    dll.find_node(99)
    
    # Delete operations
    dll.delete_value(20)
    dll.delete_at_head()
    dll.delete_at_tail()
    
    # Size and empty check
    dll.get_size()
    dll.is_empty()
    
    print("\n=== DEMO: Collision Handling ===")
    
    # Test collision handling with duplicates
    dll2 = DoublyLinkedListOptimized()
    for i in [5, 5, 5, 10, 10, 15]:
        dll2.insert_at_tail(i)
    
    dll2.find_node(5)  # Should show collision count
    dll2.delete_value(5)  # Should delete first occurrence
    dll2.traverse_forward()

if __name__ == "__main__":
    import random
    demo_operations()
