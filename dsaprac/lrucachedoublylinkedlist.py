# Design a doubly linked list data structure that follows the constraints of a Least Recently Used (LRU) cache.

# Implement the LRUCache class:

# LRUCache(int capacity) Initialize the LRU cache with positive size capacity.
# int get(int key) Return the value of the key if the key exists, otherwise return -1.
# void put(int key, int value) Update the value of the key if the key exists. Otherwise, add the key-value pair to the cache. If the number of keys exceeds the capacity from this operation, evict the least recently used key.
# The functions get and put must each run in O(1) average time complexity.

 

# Example 1:

# Input
# ["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"]
# [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]
# Output
# [null, null, null, 1, null, -1, null, -1, 3, 4]

# Explanation
# LRUCache lRUCache = new LRUCache(2);
# lRUCache.put(1, 1); // cache is {1=1}
# lRUCache.put(2, 2); // cache is {1=1, 2=2}
# lRUCache.get(1);    // return 1
# lRUCache.put(3, 3); // LRU key was 2, evicts key 2, cache is {1=1, 3=3}
# lRUCache.get(2);    // returns -1 (not found)
# lRUCache.put(4, 4); // LRU key was 1, evicts key 1, cache is {4=4, 3=3}
# lRUCache.get(1);    // return -1 (not found)
# lRUCache.get(3);    // return 3
# lRUCache.get(4);    // return 4

class Node:
    def __init__(self, key=0, value=0):
        self.key = key
        self.value = value
        self.prev = None
        self.next = None

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}
        self.head = Node()
        self.tail = Node()
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def get(self, key):
        if key in self.cache:
            node = self.cache[key]
            self._remove(node)
            self._add(node)
            return node.value
        return -1
    
    def put(self, key, value):
        if key in self.cache:
            self._remove(self.cache[key])
        node = Node(key, value)
        self._add(node)
        self.cache[key] = node
        if len(self.cache) > self.capacity:
            node = self.head.next
            self._remove(node)
            del self.cache[node.key]
    
    def _add(self, node):
        prev = self.tail.prev
        prev.next = node
        node.prev = prev
        node.next = self.tail
        self.tail.prev = node
    
    def _remove(self, node):
        prev = node.prev
        next = node.next
        prev.next = next
        next.prev = prev

# Test case for the example in lines 14-18
def test_example_case():
    """
    Test case for the example provided in lines 14-18:
    ["LRUCache", "put", "put", "get", "put", "get", "put", "get", "get", "get"]
    [[2], [1, 1], [2, 2], [1], [3, 3], [2], [4, 4], [1], [3], [4]]
    Expected output: [null, null, null, 1, null, -1, null, -1, 3, 4]
    """
    print("Running test case for example in lines 14-18...")
    
    # Initialize LRU cache with capacity 2
    lru_cache = LRUCache(2)
    print("LRUCache created with capacity 2")
    
    # Put key 1 with value 1
    lru_cache.put(1, 1)
    print("put(1, 1) - cache: {1=1}")
    
    # Put key 2 with value 2
    lru_cache.put(2, 2)
    print("put(2, 2) - cache: {1=1, 2=2}")
    
    # Get key 1, should return 1
    result1 = lru_cache.get(1)
    print(f"get(1) - returned: {result1} (expected: 1)")
    assert result1 == 1, f"Expected 1, got {result1}"
    
    # Put key 3 with value 3 (evicts key 2)
    lru_cache.put(3, 3)
    print("put(3, 3) - LRU key was 2, evicts key 2, cache: {1=1, 3=3}")
    
    # Get key 2, should return -1 (not found)
    result2 = lru_cache.get(2)
    print(f"get(2) - returned: {result2} (expected: -1)")
    assert result2 == -1, f"Expected -1, got {result2}"
    
    # Put key 4 with value 4 (evicts key 1)
    lru_cache.put(4, 4)
    print("put(4, 4) - LRU key was 1, evicts key 1, cache: {4=4, 3=3}")
    
    # Get key 1, should return -1 (not found)
    result3 = lru_cache.get(1)
    print(f"get(1) - returned: {result3} (expected: -1)")
    assert result3 == -1, f"Expected -1, got {result3}"
    
    # Get key 3, should return 3
    result4 = lru_cache.get(3)
    print(f"get(3) - returned: {result4} (expected: 3)")
    assert result4 == 3, f"Expected 3, got {result4}"
    
    # Get key 4, should return 4
    result5 = lru_cache.get(4)
    print(f"get(4) - returned: {result5} (expected: 4)")
    assert result5 == 4, f"Expected 4, got {result5}"
    
    print("All test cases passed! ")

if __name__ == "__main__":
    test_example_case()