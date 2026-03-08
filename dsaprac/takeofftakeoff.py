# Takeoff - Python Code Examples for DSA Questions

# Q1 - Slow Customer Report (O(n^2) -> O(n) optimization)
def slow_customer_report(customers, orders):
    """O(n^2) - Nested loops"""
    results = []
    for customer in customers:
        customer_orders = []
        for order in orders:
            if order.customer_id == customer.id:
                customer_orders.append(order)
        results.append((customer, customer_orders))
    return results

def optimized_customer_report(customers, orders):
    """O(n) - Using hash map"""
    order_map = {}
    for order in orders:
        if order.customer_id not in order_map:
            order_map[order.customer_id] = []
        order_map[order.customer_id].append(order)
    
    results = []
    for customer in customers:
        results.append((customer, order_map.get(customer.id, [])))
    return results

# Q2 - E-commerce Order Processing (O(n^2) -> O(n log n))
def naive_fraud_detection(orders):
    """O(n^2) - Compare all pairs"""
    suspicious = []
    for i, order1 in enumerate(orders):
        for order2 in orders[i+1:]:
            if (order1.card == order2.card and 
                order1.postcode == order2.postcode):
                suspicious.append((order1, order2))
    return suspicious

def optimized_fraud_detection(orders):
    """O(n log n) - Using hash map"""
    card_postcode_map = {}
    for order in orders:
        key = (order.card, order.postcode)
        if key not in card_postcode_map:
            card_postcode_map[key] = []
        card_postcode_map[key].append(order)
    
    suspicious = []
    for key, matching_orders in card_postcode_map.items():
        if len(matching_orders) > 1:
            for i in range(len(matching_orders)):
                for j in range(i+1, len(matching_orders)):
                    suspicious.append((matching_orders[i], matching_orders[j]))
    return suspicious

# Q3 - Log File Analyzer (Array -> Linked List)
class LogArray:
    """O(n) for middle insertions"""
    def __init__(self):
        self.logs = []
    
    def insert_middle(self, index, log_entry):
        self.logs.insert(index, log_entry)  # O(n) shift

class LogLinkedList:
    """O(1) for middle insertions"""
    class Node:
        def __init__(self, data):
            self.data = data
            self.next = None
    
    def __init__(self):
        self.head = None
    
    def insert_middle(self, position, log_entry):
        new_node = self.Node(log_entry)
        if position == 0:
            new_node.next = self.head
            self.head = new_node
            return
        
        current = self.head
        for _ in range(position - 1):
            if current is None or current.next is None:
                break
            current = current.next
        
        if current:
            new_node.next = current.next
            current.next = new_node
        else:
            # Handle empty list or invalid position
            if self.head is None:
                self.head = new_node

# Q4 - Image Processing (2D to 1D indexing)
def pixel_index_2d_to_1d(row, col, width):
    """Row-major storage indexing"""
    return row * width + col

def triangular_index(i, j):
    """Triangular matrix indexing (i >= j)"""
    return i * (i + 1) // 2 + j

class SparseMatrix:
    """Memory-efficient sparse matrix"""
    def __init__(self):
        self.data = {}  # {(row, col): value}
    
    def set(self, row, col, value):
        if value != 0:
            self.data[(row, col)] = value
        elif (row, col) in self.data:
            del self.data[(row, col)]
    
    def get(self, row, col):
        return self.data.get((row, col), 0)

# Q5 - Music Streaming Queue (Array vs Linked List)
class ArrayQueue:
    """Good for random access, bad for insertions"""
    def __init__(self):
        self.songs = []
    
    def insert_at(self, index, song):
        self.songs.insert(index, song)  # O(n)
    
    def get_song(self, index):
        return self.songs[index]  # O(1)
    
    def remove_song(self, index):
        if 0 <= index < len(self.songs):
            del self.songs[index]  # O(n)
            return True
        return False

class LinkedListQueue:
    """Good for insertions, bad for random access"""
    class Node:
        def __init__(self, song):
            self.song = song
            self.next = None
    
    def __init__(self):
        self.head = None
    
    def insert_at(self, position, song):
        new_node = self.Node(song)
        # O(position) traversal + O(1) insertion
        
        if position == 0 or not self.head:
            # Insert at head
            new_node.next = self.head
            self.head = new_node
        else:
            # Insert at position
            current = self.head
            current_pos = 0
            while current.next and current_pos < position - 1:
                current = current.next
                current_pos += 1
            new_node.next = current.next
            current.next = new_node
    
    def get_song(self, index):
        # O(index) traversal
        current = self.head
        for _ in range(index):
            if current is None:
                return None
            current = current.next
        return current.song if current else None
    
    # O(index) traversal + O(1) deletion
    def remove_song(self, index):
        if not self.head:
            return False
        
        # Remove head
        if index == 0:
            self.head = self.head.next
            return True
        
        # Remove at other positions
        current = self.head
        current_index = 0
        
        while current.next and current_index < index - 1:
            current = current.next
            current_index += 1
        
        if current.next and current_index == index - 1:
            current.next = current.next.next
            return True
        
        return False

        

# Q6 - Undo/Redo System (Doubly Linked List)
class UndoRedoSystem:
    class State:
        def __init__(self, data):
            self.data = data
            self.prev = None
            self.next = None
    
    def __init__(self):
        self.current = None
    
    def add_state(self, data):
        new_state = self.State(data)
        new_state.prev = self.current
        if self.current:
            self.current.next = new_state
        self.current = new_state
        # Clear redo history
        self.current.next = None
    
    def undo(self):
        if self.current and self.current.prev:
            self.current = self.current.prev
            return self.current.data
        return None
    
    def redo(self):
        if self.current and self.current.next:
            self.current = self.current.next
            return self.current.data
        return None

# Q7 - Browser Navigation (Two Stacks)
class BrowserNavigation:
    def __init__(self):
        self.back_stack = []
        self.forward_stack = []
        self.current_page = None
    
    def visit(self, page):
        if self.current_page:
            self.back_stack.append(self.current_page)
        self.current_page = page
        self.forward_stack.clear()  # Clear forward history
    
    def back(self):
        if self.back_stack:
            self.forward_stack.append(self.current_page)
            self.current_page = self.back_stack.pop()
            return self.current_page
        return None
    
    def forward(self):
        if self.forward_stack:
            self.back_stack.append(self.current_page)
            self.current_page = self.forward_stack.pop()
            return self.current_page
        return None

# Q8 - Print Server (Queue with Circular Buffer)
from collections import deque

class PrintServer:
    def __init__(self, max_size=1000):
        self.queue = deque(maxlen=max_size)
    
    def add_job(self, job):
        self.queue.append(job)  # O(1)
    
    def process_job(self):
        if self.queue:
            return self.queue.popleft()  # O(1)
        return None
    
    def is_empty(self):
        return len(self.queue) == 0

# Q9 - Movie Recommendation (Sorting Algorithms)
def sort_movies_timsort(movies, key):
    """Timsort - good for large, partially sorted data"""
    return sorted(movies, key=key, reverse=True)  # Python's built-in uses Timsort

def sort_movies_insertion(movies, key):
    """Insertion sort - good for small or nearly sorted data"""
    for i in range(1, len(movies)):
        j = i
        while j > 0 and key(movies[j-1]) > key(movies[j]):
            movies[j], movies[j-1] = movies[j-1], movies[j]
            j -= 1
    return movies

# Q10 - High Frequency Trading (Balanced BST)
import bisect

class BSTPriceBook:
    """Balanced BST for O(log n) range queries regardless of result size"""
    class TreeNode:
        def __init__(self, val):
            self.val = val
            self.left = None
            self.right = None
            self.height = 1
            self.min_val = val
            self.max_val = val
    
    def __init__(self):
        self.root = None
    
    def _get_height(self, node):
        return node.height if node else 0
    
    def _get_balance(self, node):
        return self._get_height(node.left) - self._get_height(node.right) if node else 0
    
    def _update_min_max(self, node):
        if not node:
            return
        
        # Start with current node's value
        node.min_val = node.val
        node.max_val = node.val
        
        # Update from left child
        if node.left:
            node.min_val = min(node.min_val, node.left.min_val)
            node.max_val = max(node.max_val, node.left.max_val)
        
        # Update from right child  
        if node.right:
            node.min_val = min(node.min_val, node.right.min_val)
            node.max_val = max(node.max_val, node.right.max_val)
    
    def _rotate_right(self, y):
        x = y.left
        T2 = x.right
        
        x.right = y
        y.left = T2
        
        y.height = 1 + max(self._get_height(y.left), self._get_height(y.right))
        x.height = 1 + max(self._get_height(x.left), self._get_height(x.right))
        
        self._update_min_max(y)
        self._update_min_max(x)
        
        return x
    
    def _rotate_left(self, x):
        y = x.right
        T2 = y.left
        
        y.left = x
        x.right = T2
        
        x.height = 1 + max(self._get_height(x.left), self._get_height(x.right))
        y.height = 1 + max(self._get_height(y.left), self._get_height(y.right))
        
        self._update_min_max(x)
        self._update_min_max(y)
        
        return y
    
    def _insert_node(self, node, val):
        if not node:
            return self.TreeNode(val)
        
        if val < node.val:
            node.left = self._insert_node(node.left, val)
        elif val > node.val:
            node.right = self._insert_node(node.right, val)
        else:
            return node  # Duplicate
        
        node.height = 1 + max(self._get_height(node.left), self._get_height(node.right))
        self._update_min_max(node)
        
        balance = self._get_balance(node)
        
        # Left Left
        if balance > 1 and val < node.left.val:
            return self._rotate_right(node)
        
        # Right Right
        if balance < -1 and val > node.right.val:
            return self._rotate_left(node)
        
        # Left Right
        if balance > 1 and val > node.left.val:
            node.left = self._rotate_left(node.left)
            return self._rotate_right(node)
        
        # Right Left
        if balance < -1 and val < node.right.val:
            node.right = self._rotate_right(node.right)
            return self._rotate_left(node)
        
        return node
    
    def add_price(self, price):
        self.root = self._insert_node(self.root, price)
    
    def get_prices_in_range(self, low, high):
        result = []
        self._range_query(self.root, low, high, result)
        return result
    
    def _range_query(self, node, low, high, result):
        if not node:
            return
        
        # If node's range doesn't overlap with query range, prune
        if node.max_val < low or node.min_val > high:
            return
        
        # If node's range is completely within query range, add all
        if low <= node.min_val and node.max_val <= high:
            self._inorder_traversal(node, result)
            return
        
        # Otherwise, recursively check children
        self._range_query(node.left, low, high, result)
        
        if low <= node.val <= high:
            result.append(node.val)
        
        self._range_query(node.right, low, high, result)
    
    def _inorder_traversal(self, node, result):
        if not node:
            return
        self._inorder_traversal(node.left, result)
        result.append(node.val)
        self._inorder_traversal(node.right, result)

# Keep original for backward compatibility
class PriceBook:
    """Maintain sorted prices using bisect (O(log n))"""
    def __init__(self):
        self.prices = []
    
    def add_price(self, price):
        bisect.insort(self.prices, price)  # O(log n)
    
    def get_prices_in_range(self, low, high):
        left = bisect.bisect_left(self.prices, low)
        right = bisect.bisect_right(self.prices, high)
        return self.prices[left:right]

# Q11 - Search Bar Autocomplete (Binary Search)
class Autocomplete:
    def __init__(self, words):
        self.words = sorted(words)
    
    def autocomplete(self, prefix):
        """Binary search for prefix bounds"""
        import bisect
        left = bisect.bisect_left(self.words, prefix)
        # Create upper bound by incrementing last character
        upper_prefix = prefix[:-1] + chr(ord(prefix[-1]) + 1) if prefix else prefix + chr(127)
        right = bisect.bisect_left(self.words, upper_prefix)
        return self.words[left:right]

# Q12 - Routing System (Non-uniform Data)
class SpatialIndex:
    """Quadtree for non-uniform coordinate data"""
    class Node:
        def __init__(self, bounds, depth=0):
            self.bounds = bounds  # (x1, y1, x2, y2)
            self.depth = depth
            self.children = None
            self.points = []
    
    def __init__(self, max_depth=4, max_points=4):
        self.root = self.Node((0, 0, 1000, 1000))
        self.max_depth = max_depth
        self.max_points = max_points
    
    def insert(self, point):
        self._insert_recursive(self.root, point)
    
    def _insert_recursive(self, node, point):
        if node.depth >= self.max_depth or len(node.points) < self.max_points:
            node.points.append(point)
            return
        
        if not node.children:
            self._subdivide(node)
        
        # Insert into appropriate child
        for child in node.children:
            if self._point_in_bounds(point, child.bounds):
                self._insert_recursive(child, point)
                break
    
    def _subdivide(self, node):
        x1, y1, x2, y2 = node.bounds
        mx, my = (x1 + x2) / 2, (y1 + y2) / 2
        node.children = [
            self.Node((x1, y1, mx, my), node.depth + 1),
            self.Node((mx, y1, x2, my), node.depth + 1),
            self.Node((x1, my, mx, y2), node.depth + 1),
            self.Node((mx, my, x2, y2), node.depth + 1)
        ]
    
    def _point_in_bounds(self, point, bounds):
        x, y = point
        x1, y1, x2, y2 = bounds
        return x1 <= x <= x2 and y1 <= y <= y2

# Q13 - Login Authentication (Hash Table)
class ChainingAuthSystem:
    """Hash table with chaining for collision resolution"""
    def __init__(self, capacity=1000):
        self.capacity = capacity
        self.size = 0
        self.buckets = [[] for _ in range(capacity)]
        self.load_factor = 0.0
    
    def _hash(self, username):
        return hash(username) % self.capacity
    
    def add_user(self, username, password_hash):
        if self.load_factor > 0.7:
            self._resize()
        
        index = self._hash(username)
        bucket = self.buckets[index]
        
        # Check if user already exists
        for i, (user, _) in enumerate(bucket):
            if user == username:
                bucket[i] = (username, password_hash)
                return
        
        # Add new user
        bucket.append((username, password_hash))
        self.size += 1
        self.load_factor = self.size / self.capacity
    
    def authenticate(self, username, password_hash):
        index = self._hash(username)
        bucket = self.buckets[index]
        
        for user, stored_hash in bucket:
            if user == username:
                return stored_hash == password_hash
        return False
    
    def _resize(self):
        new_capacity = self.capacity * 2
        new_buckets = [[] for _ in range(new_capacity)]
        
        for bucket in self.buckets:
            for username, password_hash in bucket:
                new_index = hash(username) % new_capacity
                new_buckets[new_index].append((username, password_hash))
        
        self.capacity = new_capacity
        self.buckets = new_buckets

class OpenAddressingAuthSystem:
    """Hash table with open addressing (linear probing) for collision resolution"""
    def __init__(self, capacity=1000):
        self.capacity = capacity
        self.size = 0
        self.keys = [None] * capacity
        self.values = [None] * capacity
        self.load_factor = 0.0
        self.DELETED = object()  # Tombstone for deleted entries
    
    def _hash(self, username):
        return hash(username) % self.capacity
    
    def _probe(self, username):
        """Linear probing to find slot"""
        index = self._hash(username)
        
        for i in range(self.capacity):
            current = (index + i) % self.capacity
            if self.keys[current] is None or self.keys[current] == username:
                return current
        return None  # Table is full
    
    def add_user(self, username, password_hash):
        if self.load_factor > 0.7:
            self._resize()
        
        index = self._probe(username)
        if index is None:
            return False  # Table full
        
        if self.keys[index] is None:
            self.size += 1
        elif self.keys[index] == self.DELETED:
            self.size += 1
        
        self.keys[index] = username
        self.values[index] = password_hash
        self.load_factor = self.size / self.capacity
        return True
    
    def authenticate(self, username, password_hash):
        index = self._hash(username)
        
        for i in range(self.capacity):
            current = (index + i) % self.capacity
            key = self.keys[current]
            
            if key is None:
                return False  # Empty slot means user not found
            elif key == self.DELETED:
                continue  # Skip deleted entries
            elif key == username:
                return self.values[current] == password_hash
        
        return False
    
    def _resize(self):
        new_capacity = self.capacity * 2
        new_keys = [None] * new_capacity
        new_values = [None] * new_capacity
        
        for i in range(self.capacity):
            if self.keys[i] is not None and self.keys[i] != self.DELETED:
                username = self.keys[i]
                password_hash = self.values[i]
                
                # Rehash to new position
                new_index = hash(username) % new_capacity
                for j in range(new_capacity):
                    current = (new_index + j) % new_capacity
                    if new_keys[current] is None:
                        new_keys[current] = username
                        new_values[current] = password_hash
                        break
        
        self.capacity = new_capacity
        self.keys = new_keys
        self.values = new_values
        self.load_factor = self.size / self.capacity

class AuthSystem:
    """Unified Auth System with switchable collision resolution"""
    def __init__(self, method="chaining", capacity=1000):
        self.method = method
        if method == "chaining":
            self.system = ChainingAuthSystem(capacity)
        elif method == "open_addressing":
            self.system = OpenAddressingAuthSystem(capacity)
        else:
            raise ValueError("Method must be 'chaining' or 'open_addressing'")
    
    def add_user(self, username, password_hash):
        return self.system.add_user(username, password_hash)
    
    def authenticate(self, username, password_hash):
        return self.system.authenticate(username, password_hash)
    
    def get_load_factor(self):
        return self.system.load_factor
    
    def get_capacity(self):
        return self.system.capacity

# Q14 - Caching Layer (Hash Table with LRU)
from collections import OrderedDict

class LRUCache:
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = OrderedDict()
    
    def get(self, key):
        if key in self.cache:
            # Move to end (most recently used)
            self.cache.move_to_end(key)
            return self.cache[key]
        return None
    
    def put(self, key, value):
        if key in self.cache:
            self.cache.move_to_end(key)
        self.cache[key] = value
        
        if len(self.cache) > self.capacity:
            # Remove least recently used
            self.cache.popitem(last=False)
    
    def remove(self, key):
        if key in self.cache:
            del self.cache[key]

# Q15 - Folder Size Calculation (Recursion)
class FileSystem:
    def __init__(self):
        self.structure = {}
    
    def add_folder(self, path, size=0):
        parts = path.strip('/').split('/')
        current = self.structure
        
        # Navigate to the parent directory
        for part in parts[:-1]:
            if part not in current:
                current[part] = {}
            elif not isinstance(current[part], dict):
                # If there's a file where we want a folder, convert to folder
                current[part] = {}
            current = current[part]
        
        # Handle the final part (file or folder)
        final_part = parts[-1]
        if final_part in current:
            # If it already exists and is a folder, don't overwrite with size
            if isinstance(current[final_part], dict):
                return
            # If it's a file, update its size
            current[final_part] = size
        else:
            # Check if this looks like a file (has extension) or folder
            if '.' in final_part and size > 0:
                current[final_part] = size
            else:
                current[final_part] = {}
    
    def calculate_size(self, path):
        """Recursive folder size calculation"""
        if path == "/" or path == "":
            # Root path - calculate size of entire structure
            return self._calculate_recursive(self.structure)
        
        parts = path.strip('/').split('/')
        current = self.structure
        for part in parts:
            if part not in current:
                return 0
            current = current[part]
        
        return self._calculate_recursive(current)
    
    def _calculate_recursive(self, node, visited=None):
        if visited is None:
            visited = set()

        # Check for circular reference
        if id(node) in visited:
            return 0  # or raise an exception
        
        visited.add(id(node))
        if isinstance(node, int):
            visited.remove(id(node))
            return node
        
        total = 0
        for child in node.values():
            total += self._calculate_recursive(child, visited)
        
        visited.remove(id(node))
        return total

# Q16 - JSON/XML Parser (Recursion)
def parse_json_recursive(data):
    """Recursive JSON parsing"""
    if isinstance(data, dict):
        result = {}
        for key, value in data.items():
            result[key] = parse_json_recursive(value)
        return result
    elif isinstance(data, list):
        return [parse_json_recursive(item) for item in data]
    else:
        return data

# Q17 - Sudoku Solver (Backtracking)
class SudokuSolver:
    def solve(self, board):
        print("Solving Sudoku...")
        if self._solve_recursive(board):
            return board
        return None
    
    def _solve_recursive(self, board):
        empty = self._find_empty(board)
        if not empty:
            return True
        
        row, col = empty
        for num in range(1, 10):
            if self._is_valid(board, num, row, col):
                board[row][col] = num
                if self._solve_recursive(board):
                    return True
                board[row][col] = 0  # Backtrack
        
        return False
    
    def _find_empty(self, board):
        """Find first empty cell (0)"""
        for i in range(9):
            for j in range(9):
                if board[i][j] == 0:
                    return (i, j)
        return None
    
    def _is_valid(self, board, num, row, col):
        # Check row, column, and 3x3 box
        # Add bounds checking to prevent index errors
        if not (0 <= row < 9 and 0 <= col < 9):
            return False
        
        for i in range(9):
            if board[row][i] == num or board[i][col] == num:
                return False
        
        # Check 3x3 box
        box_row, box_col = 3 * (row // 3), 3 * (col // 3)
        for i in range(3):
            for j in range(3):
                if board[box_row + i][box_col + j] == num:
                    return False
        
        return True

# Q18 - Access Control Engine
class AccessControlEngine:
    def __init__(self):
        self.rules = []
    
    def add_rule(self, conditions, access_level):
        self.rules.append((conditions, access_level))
    
    def evaluate_access(self, user_attributes):
        valid_combinations = []
        self._backtrack(user_attributes, 0, [], valid_combinations)
        return valid_combinations
    
    def _backtrack(self, attributes, rule_index, current_combination, valid):
        if rule_index == len(self.rules):
            if current_combination:
                valid.append(current_combination.copy())
            return
        
        conditions, access_level = self.rules[rule_index]
        if self._match_conditions(attributes, conditions):
            current_combination.append(access_level)
            self._backtrack(attributes, rule_index + 1, current_combination, valid)
            current_combination.pop()
        
        # Skip this rule
        self._backtrack(attributes, rule_index + 1, current_combination, valid)
    
    def _match_conditions(self, attributes, conditions):
        for key, value in conditions.items():
            if attributes.get(key) != value:
                return False
        return True

# Q19 - Directory Tree Viewer (Tree Traversal)
class DirectoryTree:
    class Node:
        def __init__(self, name, is_file=False):
            self.name = name
            self.is_file = is_file
            self.children = []
    
    def __init__(self):
        self.root = None
    
    def add_node(self, name, is_file=False, parent_path=None):
        # Create new node
        new_node = self.Node(name, is_file)
        
        # If this is the root node
        if parent_path is None:
            self.root = new_node
            return
        
        # Find parent node and add child
        parent_node = self._find_node(self.root, parent_path)
        if parent_node:
            parent_node.children.append(new_node)
    
    def _find_node(self, current_node, target_path):
        """Find node by path using DFS"""
        if not current_node:
            return None
        
        if current_node.name == target_path:
            return current_node
        
        for child in current_node.children:
            result = self._find_node(child, target_path)
            if result:
                return result
        
        return None
    
    def display_tree(self):
        """Pre-order traversal for natural tree view"""
        if self.root:
            self._display_recursive(self.root, "")
    
    def _display_recursive(self, node, prefix):
        print(prefix + "|-- " + node.name)
        new_prefix = prefix + "|   "
        for child in node.children:
            self._display_recursive(child, new_prefix)

# Q20 - Spell Checker (Trie)
class TrieNode:
    def __init__(self):
        self.children = {}
        self.is_end_of_word = False

class Trie:
    def __init__(self):
        self.root = TrieNode()
    
    def insert(self, word):
        current = self.root
        for char in word:
            if char not in current.children:
                current.children[char] = TrieNode()
            current = current.children[char]
        current.is_end_of_word = True
    
    def autocomplete(self, prefix):
        suggestions = []
        node = self._find_node(prefix)
        if node:
            self._collect_words(node, prefix, suggestions)
        return suggestions
    
    def _find_node(self, prefix):
        current = self.root
        for char in prefix:
            if char not in current.children:
                return None
            current = current.children[char]
        return current
    
    def _collect_words(self, node, prefix, suggestions):
        if node.is_end_of_word:
            suggestions.append(prefix)
        
        for char, child in node.children.items():
            self._collect_words(child, prefix + char, suggestions)

# Q21 - Database Index (B-Tree simulation)
class BTreeNode:
    def __init__(self, leaf=True):
        self.leaf = leaf
        self.keys = []
        self.children = []
        self.values = []

class BTree:
    def __init__(self, order=4):
        self.root = BTreeNode()
        self.order = order
    
    def search(self, key):
        return self._search_recursive(self.root, key)
    
    def _search_recursive(self, node, key):
        i = 0
        while i < len(node.keys) and key > node.keys[i]:
            i += 1
        
        if i < len(node.keys) and key == node.keys[i]:
            return node.values[i]
        
        if node.leaf:
            return None
        
        return self._search_recursive(node.children[i], key)
    
    def insert(self, key, value):
        # Simplified B-tree insertion
        if len(self.root.keys) == 2 * self.order - 1:
            new_root = BTreeNode(leaf=False)
            new_root.children.append(self.root)
            self._split_child(new_root, 0)
            self.root = new_root
        self._insert_non_full(self.root, key, value)
    
    def _insert_non_full(self, node, key, value):
        """Insert key into non-full node"""
        i = len(node.keys) - 1
        
        if node.leaf:
            # Insert into leaf node
            node.keys.append(None)
            node.values.append(None)
            
            while i >= 0 and key < node.keys[i]:
                node.keys[i + 1] = node.keys[i]
                node.values[i + 1] = node.values[i]
                i -= 1
            
            node.keys[i + 1] = key
            node.values[i + 1] = value
        else:
            # Find child to insert into
            while i >= 0 and key < node.keys[i]:
                i -= 1
            i += 1
            
            # Split child if full
            if len(node.children[i].keys) == 2 * self.order - 1:
                self._split_child(node, i)
                
                # After split, determine which child to use
                if key > node.keys[i]:
                    i += 1
            
            self._insert_non_full(node.children[i], key, value)
    
    def _split_child(self, parent, index):
        """Split full child node at given index"""
        order = self.order
        child = parent.children[index]
        
        # Create new node that will hold keys after median
        new_node = BTreeNode(leaf=child.leaf)
        
        # Copy last (order-1) keys and values to new node
        new_node.keys = child.keys[order:]  # keys after median
        new_node.values = child.values[order:]
        
        # Median key moves up to parent
        median_key = child.keys[order - 1]
        median_value = child.values[order - 1]
        
        # Reduce original child size
        child.keys = child.keys[:order - 1]  # keys before median
        child.values = child.values[:order - 1]
        
        # If not leaf, copy children too
        if not child.leaf:
            new_node.children = child.children[order:]
            child.children = child.children[:order]
        
        # Insert new child into parent
        parent.children.insert(index + 1, new_node)
        parent.keys.insert(index, median_key)
        parent.values.insert(index, median_value)
    
    def delete(self, key):
        """Delete key from B-tree"""
        if not self.root:
            return False
        
        self._delete_recursive(self.root, key)
        
        # If root becomes empty and has children, make first child new root
        if len(self.root.keys) == 0 and not self.root.leaf:
            self.root = self.root.children[0]
        
        return True
    
    def _delete_recursive(self, node, key):
        """Recursively delete key from subtree rooted at node"""
        # Find the key
        i = 0
        while i < len(node.keys) and key > node.keys[i]:
            i += 1
        
        # Case 1: Key found in this node
        if i < len(node.keys) and key == node.keys[i]:
            if node.leaf:
                # Simple case: remove from leaf
                node.keys.pop(i)
                node.values.pop(i)
            else:
                # Complex case: remove from internal node
                self._delete_from_internal_node(node, i)
        else:
            # Case 2: Key not in this node, recurse to child
            if node.leaf:
                return  # Key not found
            
            # Ensure child has enough keys before recursing
            child = node.children[i]
            if len(child.keys) < self.order:
                self._fix_child(node, i)
            
            # After fixing, the child index might change
            if i >= len(node.children):
                i = len(node.children) - 1
            
            self._delete_recursive(node.children[i], key)
    
    def _delete_from_internal_node(self, node, index):
        """Delete key from internal node at given index"""
        key = node.keys[index]
        
        # If left child has enough keys, find predecessor
        if len(node.children[index].keys) >= self.order:
            pred_node, pred_key, pred_val = self._get_predecessor(node.children[index])
            node.keys[index] = pred_key
            node.values[index] = pred_val
            self._delete_recursive(pred_node, pred_key)
        
        # If right child has enough keys, find successor
        elif len(node.children[index + 1].keys) >= self.order:
            succ_node, succ_key, succ_val = self._get_successor(node.children[index + 1])
            node.keys[index] = succ_key
            node.values[index] = succ_val
            self._delete_recursive(succ_node, succ_key)
        
        # If both children have minimum keys, merge and delete
        else:
            self._merge_children(node, index)
            self._delete_recursive(node.children[index], key)
    
    def _get_predecessor(self, node):
        """Find predecessor (rightmost key in left subtree)"""
        while not node.leaf:
            node = node.children[-1]
        return node, node.keys[-1], node.values[-1]
    
    def _get_successor(self, node):
        """Find successor (leftmost key in right subtree)"""
        while not node.leaf:
            node = node.children[0]
        return node, node.keys[0], node.values[0]
    
    def _fix_child(self, parent, index):
        """Ensure child at index has at least order keys"""
        child = parent.children[index]
        
        # Try to borrow from left sibling
        if index > 0 and len(parent.children[index - 1].keys) >= self.order:
            self._borrow_from_left(parent, index)
        
        # Try to borrow from right sibling
        elif index < len(parent.children) - 1 and len(parent.children[index + 1].keys) >= self.order:
            self._borrow_from_right(parent, index)
        
        # Merge with sibling
        else:
            if index < len(parent.children) - 1:
                self._merge_children(parent, index)
            else:
                self._merge_children(parent, index - 1)
    
    def _borrow_from_left(self, parent, index):
        """Borrow key from left sibling"""
        child = parent.children[index]
        left_sibling = parent.children[index - 1]
        
        # Move parent key down to child
        child.keys.insert(0, parent.keys[index - 1])
        child.values.insert(0, parent.values[index - 1])
        
        # Move left sibling's last key up to parent
        parent.keys[index - 1] = left_sibling.keys.pop()
        parent.values[index - 1] = left_sibling.values.pop()
        
        # If not leaf, move child pointer
        if not left_sibling.leaf:
            child.children.insert(0, left_sibling.children.pop())
    
    def _borrow_from_right(self, parent, index):
        """Borrow key from right sibling"""
        child = parent.children[index]
        right_sibling = parent.children[index + 1]
        
        # Move parent key down to child
        child.keys.append(parent.keys[index])
        child.values.append(parent.values[index])
        
        # Move right sibling's first key up to parent
        parent.keys[index] = right_sibling.keys.pop(0)
        parent.values[index] = right_sibling.values.pop(0)
        
        # If not leaf, move child pointer
        if not right_sibling.leaf:
            child.children.append(right_sibling.children.pop(0))
    
    def _merge_children(self, parent, index):
        """Merge child at index with sibling at index+1"""
        child = parent.children[index]
        sibling = parent.children[index + 1]
        
        # Move parent key down to child
        child.keys.append(parent.keys[index])
        child.values.append(parent.values[index])
        
        # Merge sibling's keys and values
        child.keys.extend(sibling.keys)
        child.values.extend(sibling.values)
        
        # If not leaf, merge children
        if not sibling.leaf:
            child.children.extend(sibling.children)
        
        # Remove merged key from parent and sibling
        parent.keys.pop(index)
        parent.values.pop(index)
        parent.children.pop(index + 1)
    
    def display(self):
        """Display B-tree structure"""
        if not self.root:
            print("Empty tree")
            return
        
        self._display_recursive(self.root, 0)
    
    def _display_recursive(self, node, level):
        """Recursively display tree structure"""
        indent = "  " * level
        print(f"{indent}Level {level}: {list(zip(node.keys, node.values))}")
        
        if not node.leaf:
            for i, child in enumerate(node.children):
                self._display_recursive(child, level + 1)

# Q22 - Stock Market Order Book (Red-Black Tree)
import bisect

class OrderBook:
    def __init__(self):
        self.buy_orders = []  # Max heap simulation (sorted descending)
        self.sell_orders = []  # Min heap simulation (sorted ascending)
    
    def add_buy_order(self, price, quantity):
        # Insert in descending order
        bisect.insort(self.buy_orders, (-price, quantity))
    
    def add_sell_order(self, price, quantity):
        # Insert in ascending order
        bisect.insort(self.sell_orders, (price, quantity))
    
    def get_best_buy(self):
        if self.buy_orders:
            price, quantity = self.buy_orders[0]
            return -price, quantity
        return None
    
    def get_best_sell(self):
        if self.sell_orders:
            return self.sell_orders[0]
        return None

# Q23 - Credit Risk Model (Decision Tree)
class DecisionNode:
    def __init__(self, feature=None, threshold=None, left=None, right=None, value=None):
        self.feature = feature
        self.threshold = threshold
        self.left = left
        self.right = right
        self.value = value  # For leaf nodes

class CreditRiskModel:
    def __init__(self):
        self.tree = None
    
    def train(self, features, labels):
        self.tree = self._build_tree(features, labels)
    
    def _build_tree(self, features, labels, depth=0, max_depth=3):
        if depth >= max_depth or len(set(labels)) == 1:
            return DecisionNode(value=max(set(labels), key=labels.count))
        
        best_feature, best_threshold = self._find_best_split(features, labels)
        left_indices = [i for i, f in enumerate(features) if f[best_feature] <= best_threshold]
        right_indices = [i for i, f in enumerate(features) if f[best_feature] > best_threshold]
        
        left_features = [features[i] for i in left_indices]
        left_labels = [labels[i] for i in left_indices]
        right_features = [features[i] for i in right_indices]
        right_labels = [labels[i] for i in right_indices]
        
        left_tree = self._build_tree(left_features, left_labels, depth + 1, max_depth)
        right_tree = self._build_tree(right_features, right_labels, depth + 1, max_depth)
        
        return DecisionNode(best_feature, best_threshold, left_tree, right_tree)
    
    def _find_best_split(self, features, labels):
        # Simplified: find best split based on information gain
        best_gain = 0
        best_feature = 0
        best_threshold = 0
        
        for feature_idx in range(len(features[0])):
            values = [f[feature_idx] for f in features]
            for threshold in set(values):
                gain = self._information_gain(features, labels, feature_idx, threshold)
                if gain > best_gain:
                    best_gain = gain
                    best_feature = feature_idx
                    best_threshold = threshold
        
        return best_feature, best_threshold
    
    def _information_gain(self, features, labels, feature_idx, threshold):
        """Calculate actual information gain for a split"""
        from collections import Counter
        
        # Calculate entropy before split
        total_entropy = self._entropy(labels)
        
        # Split data based on threshold
        left_labels = [labels[i] for i, f in enumerate(features) if f[feature_idx] <= threshold]
        right_labels = [labels[i] for i, f in enumerate(features) if f[feature_idx] > threshold]
        
        if not left_labels or not right_labels:
            return 0
        
        # Calculate weighted entropy after split
        left_weight = len(left_labels) / len(labels)
        right_weight = len(right_labels) / len(labels)
        
        left_entropy = self._entropy(left_labels)
        right_entropy = self._entropy(right_labels)
        
        weighted_entropy = left_weight * left_entropy + right_weight * right_entropy
        
        # Information gain = reduction in entropy
        return total_entropy - weighted_entropy
    
    def _entropy(self, labels):
        """Calculate entropy of a label distribution"""
        from collections import Counter
        import math
        
        if not labels:
            return 0
        
        counts = Counter(labels)
        total = len(labels)
        entropy = 0
        
        for count in counts.values():
            if count > 0:
                probability = count / total
                entropy -= probability * math.log2(probability)
        
        return entropy
    
    def predict(self, features):
        node = self.tree
        while node.feature is not None:
            if features[node.feature] <= node.threshold:
                node = node.left
            else:
                node = node.right
        return node.value

# Q24 - Rule-based Access Engine (Decision Tree for Explainability)
class RuleBasedAccessEngine:
    def __init__(self):
        self.rules = []
        self.all_access_paths = []
    
    def add_rule(self, condition, access_level, explanation):
        self.rules.append({
            'condition': condition,
            'access_level': access_level,
            'explanation': explanation
        })
    
    def evaluate_access(self, user_attributes):
        """Original forward evaluation (non-backtracking)"""
        applied_rules = []
        
        for rule in self.rules:
            if self._evaluate_condition(user_attributes, rule['condition']):
                applied_rules.append({
                    'access_level': rule['access_level'],
                    'explanation': rule['explanation']
                })
        
        return applied_rules
    
    def evaluate_access_backtracking(self, user_attributes):
        """Backtracking evaluation to find ALL valid access paths"""
        self.all_access_paths = []
        self._backtrack_access_paths(user_attributes, 0, [])
        return self.all_access_paths
    
    def _backtrack_access_paths(self, user_attributes, rule_index, current_path):
        """Recursive helper for backtracking access paths"""
        # Base case: checked all rules
        if rule_index == len(self.rules):
            if current_path:  # Only add non-empty paths
                self.all_access_paths.append(current_path.copy())
            return
        
        # Choice 1: Try including current rule if it matches
        rule = self.rules[rule_index]
        if self._evaluate_condition(user_attributes, rule['condition']):
            # Include this rule in the access path
            current_path.append({
                'access_level': rule['access_level'],
                'explanation': rule['explanation'],
                'rule_index': rule_index
            })
            # Recurse with this rule included
            self._backtrack_access_paths(user_attributes, rule_index + 1, current_path)
            # Backtrack: remove the rule
            current_path.pop()
        
        # Choice 2: Try excluding current rule
        self._backtrack_access_paths(user_attributes, rule_index + 1, current_path)
    
    def check_access_backtracking(self, user_attributes):
        """Check access using backtracking - returns True if any valid path exists"""
        access_paths = self.evaluate_access_backtracking(user_attributes)
        return len(access_paths) > 0
    
    def _evaluate_condition(self, attributes, condition):
        """Check if ALL condition key-value pairs match in attributes"""
        # For each key-value pair in the condition, check if it exists and matches in attributes
        for key, value in condition.items():
            if attributes.get(key) != value:
                return False
        return True
    
    def check_access(self, user_attributes):
        """Check access and return boolean result"""
        applied_rules = self.evaluate_access(user_attributes)
        return len(applied_rules) > 0

# Q25 - Shortest Path (Dijkstra's Algorithm)
import heapq

class DeliveryRouter:
    def __init__(self):
        self.graph = {}
    
    def add_edge(self, from_node, to_node, weight):
        # Add bidirectional edge for undirected graph
        if from_node not in self.graph:
            self.graph[from_node] = []
        if to_node not in self.graph:
            self.graph[to_node] = []
        
        self.graph[from_node].append((to_node, weight))
        self.graph[to_node].append((from_node, weight))  # Add reverse edge
    
    def shortest_path(self, start, end):
        distances = {node: float('inf') for node in self.graph}
        distances[start] = 0
        previous = {}
        pq = [(0, start)]
        
        while pq:
            current_dist, current = heapq.heappop(pq)
            
            if current == end:
                break
            
            if current_dist > distances[current]:
                continue
            
            for neighbor, weight in self.graph.get(current, []):
                distance = current_dist + weight
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    previous[neighbor] = current
                    heapq.heappush(pq, (distance, neighbor))
        
        # Reconstruct path
        path = []
        current = end
        while current in previous:
            path.append(current)
            current = previous[current]
        path.append(start)
        path.reverse()
        
        return path, distances[end]

# Q26 - Minimum Cost Cable Network (Kruskal's Algorithm)
class UnionFind:
    def __init__(self, vertices):
        self.parent = {v: v for v in vertices}
        self.rank = {v: 0 for v in vertices}
    
    def find(self, item):
        if self.parent[item] != item:
            self.parent[item] = self.find(self.parent[item])
        return self.parent[item]
    
    def union(self, set1, set2):
        root1 = self.find(set1)
        root2 = self.find(set2)
        
        if root1 != root2:
            if self.rank[root1] > self.rank[root2]:
                self.parent[root2] = root1
            elif self.rank[root1] < self.rank[root2]:
                self.parent[root1] = root2
            else:
                self.parent[root2] = root1
                self.rank[root1] += 1

class CableNetwork:
    def __init__(self):
        self.edges = []
        self.vertices = set()
    
    def add_edge(self, from_node, to_node, weight):
        self.edges.append((weight, from_node, to_node))
        self.vertices.add(from_node)
        self.vertices.add(to_node)
    
    def minimum_spanning_tree(self):
        """Kruskal's algorithm"""
        self.edges.sort()  # Sort by weight
        uf = UnionFind(self.vertices)
        mst = []
        
        for weight, from_node, to_node in self.edges:
            if uf.find(from_node) != uf.find(to_node):
                uf.union(from_node, to_node)
                mst.append((from_node, to_node, weight))
        
        return mst

# Q27 - Social Network Friend Recommendations (Graph Traversal)
class SocialNetwork:
    def __init__(self):
        self.graph = {}
    
    def add_friendship(self, user1, user2):
        if user1 not in self.graph:
            self.graph[user1] = set()
        if user2 not in self.graph:
            self.graph[user2] = set()
        self.graph[user1].add(user2)
        self.graph[user2].add(user1)
    
    def recommend_friends(self, user, depth=2):
        """BFS-based friend recommendations"""
        recommendations = {}
        visited = {user}
        queue = [(user, 0)]
        
        while queue:
            current_user, current_depth = queue.pop(0)
            
            if current_depth >= depth:
                continue
            
            for friend in self.graph.get(current_user, []):
                if friend not in visited:
                    visited.add(friend)
                    
                    if current_depth == 1 and friend not in self.graph.get(user, set()):
                        # Friend of friend who isn't already a friend
                        recommendations[friend] = recommendations.get(friend, 0) + 1
                    
                    queue.append((friend, current_depth + 1))
        
        # Sort by number of mutual friends
        return sorted(recommendations.items(), key=lambda x: x[1], reverse=True)
