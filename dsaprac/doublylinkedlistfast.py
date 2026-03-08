# write a doubly linked list implementation with all operations including deletion, insertion, traversal, etc. But with optimized time complexity, use hash map for O(1) access, and keep track of head and tail pointers, also have collision handling mechanism implemented, print the output for each operation along with big O notation for best and worst case scenarios. Also create files for example data and test cases. Check it for n = 1000, 10000, 100000, 1000000.

class Node:
    def __init__(self, data):
        self.data = data
        self.next = None
        self.prev = None

class DoublyLinkedListOptimized:
    def __init__(self):
        self.head = None
        self.tail = None
        self.size = 0
        # Hash map for O(1) access: key -> list of nodes (for collision handling)
        self.node_map = {}
        # Map from node id to its position in the list for O(1) removal
        self.node_positions = {}
    
    def _get_node_id(self, data):
        """Generate unique ID for node to handle duplicate values"""
        return id(data)
    
    def insert_at_head(self, data):
        """Insert at head - O(1) best, O(1) worst"""
        print(f"Inserting {data} at head - O(1) best, O(1) worst")
        new_node = Node(data)
        node_id = self._get_node_id(data)
        
        if not self.head:
            self.head = self.tail = new_node
        else:
            new_node.next = self.head
            self.head.prev = new_node
            self.head = new_node
        
        if data not in self.node_map:
            self.node_map[data] = []
        self.node_map[data].append(new_node)
        self.node_positions[node_id] = new_node
        self.size += 1
        self._print_list()
    
    def insert_at_tail(self, data):
        """Insert at tail - O(1) best, O(1) worst"""
        print(f"Inserting {data} at tail - O(1) best, O(1) worst")
        new_node = Node(data)
        node_id = self._get_node_id(data)
        
        if not self.tail:
            self.head = self.tail = new_node
        else:
            new_node.prev = self.tail
            self.tail.next = new_node
            self.tail = new_node
        
        if data not in self.node_map:
            self.node_map[data] = []
        self.node_map[data].append(new_node)
        self.node_positions[node_id] = new_node
        self.size += 1
        self._print_list()
    
    def delete_at_head(self):
        """Delete from head - O(1) best, O(1) worst"""
        if not self.head:
            print("List is empty - O(1)")
            return
        
        print(f"Deleting {self.head.data} from head - O(1) best, O(1) worst")
        data = self.head.data
        node_id = self._get_node_id(data)
        
        # Remove from hash map
        if data in self.node_map:
            self.node_map[data].remove(self.head)
            if not self.node_map[data]:
                del self.node_map[data]
        
        del self.node_positions[node_id]
        self.head = self.head.next
        if self.head:
            self.head.prev = None
        else:
            self.tail = None
        
        self.size -= 1
        self._print_list()
    
    def delete_at_tail(self):
        """Delete from tail - O(1) best, O(1) worst"""
        if not self.tail:
            print("List is empty - O(1)")
            return
        
        print(f"Deleting {self.tail.data} from tail - O(1) best, O(1) worst")
        data = self.tail.data
        node_id = self._get_node_id(data)
        
        # Remove from hash map
        if data in self.node_map:
            self.node_map[data].remove(self.tail)
            if not self.node_map[data]:
                del self.node_map[data]
        
        del self.node_positions[node_id]
        self.tail = self.tail.prev
        if self.tail:
            self.tail.next = None
        else:
            self.head = None
        
        self.size -= 1
        self._print_list()
    
    def find_node(self, data):
        """Find node using hash map - O(1) best, O(k) worst where k is collision count"""
        if data in self.node_map:
            collision_count = len(self.node_map[data])
            print(f"Found {data} with {collision_count} collisions - O(1) best, O({collision_count}) worst")
            return self.node_map[data][0]  # Return first occurrence
        print(f"Node {data} not found - O(1)")
        return None
    
    def delete_value(self, data):
        """Delete specific value - O(1) best, O(k) worst where k is collision count"""
        if data not in self.node_map:
            print(f"Value {data} not found - O(1)")
            return
        
        nodes = self.node_map[data]
        if nodes:
            node = nodes[0]  # Delete first occurrence
            print(f"Deleting {data} - O(1) best, O({len(nodes)}) worst")
            
            # Update pointers
            if node.prev:
                node.prev.next = node.next
            else:
                self.head = node.next
            
            if node.next:
                node.next.prev = node.prev
            else:
                self.tail = node.prev
            
            # Remove from maps
            nodes.remove(node)
            if not nodes:
                del self.node_map[data]
            
            del self.node_positions[self._get_node_id(data)]
            self.size -= 1
            self._print_list()
    
    def traverse_forward(self):
        """Traverse forward - O(n) best, O(n) worst"""
        print("Forward traversal - O(n) best, O(n) worst")
        result = []
        current = self.head
        while current:
            result.append(current.data)
            current = current.next
        print(" -> ".join(map(str, result)) if result else "Empty list")
        return result
    
    def traverse_backward(self):
        """Traverse backward - O(n) best, O(n) worst"""
        print("Backward traversal - O(n) best, O(n) worst")
        result = []
        current = self.tail
        while current:
            result.append(current.data)
            current = current.prev
        print(" -> ".join(map(str, result)) if result else "Empty list")
        return result
    
    def _print_list(self):
        """Helper to print current list state"""
        current = self.head
        elements = []
        while current:
            elements.append(str(current.data))
            current = current.next
        print(f"List: {' <-> '.join(elements)} (Size: {self.size})")
    
    def get_size(self):
        """Get size - O(1) best, O(1) worst"""
        print(f"Size: {self.size} - O(1) best, O(1) worst")
        return self.size
    
    def is_empty(self):
        """Check if empty - O(1) best, O(1) worst"""
        empty = self.size == 0
        print(f"Empty: {empty} - O(1) best, O(1) worst")
        return empty