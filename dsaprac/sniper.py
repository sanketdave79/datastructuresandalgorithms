# Sniper - DSA Questions and Answers
# This file contains comprehensive questions and detailed answers for Data Structures and Algorithms

import heapq
import random
from math import log2

# Q1 — Slow Customer Report
# Your backend has an API endpoint that returns a customer's history. The response time grows noticeably as the business adds more users.
# You inspect the code and find nested loops scanning the entire dataset.
# Question: Identify the algorithmic complexity and propose two ways to reduce the time complexity without changing the feature.

# Answer:
# Current complexity: O(n²) due to nested loops
# Solutions:
# 1. Use a hash map to group orders by customer_id first, then lookup - O(n)
# 2. Sort orders by customer_id and use binary search - O(n log n)
# 3. Use a database index on customer_id if using SQL

class CustomerReport:
    def __init__(self, cap=16):
        self.customers = [[] for _ in range(cap)]
    
    def _idx(self, key):
        return hash(key) % len(self.customers)
    
    def get(self, key, default=None):
        b = self.customers[self._idx(key)]
        for k, v in b:
            if k == key: return v
        return default
    
    def put(self, key, val):
        b = self.customers[self._idx(key)]
        for i, (k, _) in enumerate(b):
            if k == key:
                b[i] = (key, val); return
        b.append((key, val))
    
    def remove(self, key):
        b = self.customers[self._idx(key)]
        for i, (k, _) in enumerate(b):
            if k == key:
                b.pop(i); return True
        return False
    
    def contains(self, key):
        b = self.customers[self._idx(key)]
        for k, _ in b:
            if k == key: return True
        return False

# Q2 — Fraud Detection System
# An e-commerce platform needs to detect suspicious order patterns. Two orders are suspicious if they share the same credit card and delivery postcode within a short time window.
# Question: Design an efficient system to identify all suspicious order pairs in real-time.

# Answer:
# Use a hash map with composite key (card + postcode + time_window)
# For each new order, check if similar orders exist in the time window
# Complexity: O(n) for processing n orders, O(1) average lookup time

class FraudDetector:
    def __init__(self, time_window_sec=3600):
        self.time_window = time_window_sec
        self.suspicious_map = {}
    
    def process_order(self, order):
        # Check for suspicious patterns
        key = (order.card, order.postcode)
        current_time = order.timestamp
        
        if key in self.suspicious_map:
            for existing_order in self.suspicious_map[key]:
                if current_time - existing_order.timestamp <= self.time_window:
                    return {"suspicious": True, "order_id": order.id}
        
        # Add to tracking
        if key not in self.suspicious_map:
            self.suspicious_map[key] = []
        self.suspicious_map[key].append(order)
        
        return {"suspicious": False, "order_id": order.id}

# Q3 — Log Analysis System
# You need to analyze web server logs to find error patterns. Logs are stored chronologically, and you frequently need to insert new entries at the beginning.
# Question: Compare array vs linked list performance for this use case.

# Answer:
# Array: O(n) for insertion at beginning (shift all elements), O(1) for random access
# Linked List: O(1) for insertion at beginning, O(n) for random access
# For frequent insertions at beginning with sequential access: Linked List is better

class LogAnalyzer:
    def __init__(self):
        self.array_logs = []
        self.linked_logs = None
    
    def add_log_array(self, log_entry):
        # O(n) operation - shifts all elements
        self.array_logs.insert(0, log_entry)
    
    def add_log_linked(self, log_entry):
        # O(1) operation
        new_node = {"data": log_entry, "next": self.linked_logs}
        self.linked_logs = new_node

# Q4 — Image Processing
# You're working with large 2D image matrices that are mostly zeros (sparse). You need efficient storage and access operations.
# Question: How would you optimize memory usage and access patterns?

# Answer:
# Use sparse matrix representation: store only non-zero elements
# For 2D to 1D indexing: index = row * width + column
# Use coordinate list (COO) or compressed sparse row (CSR) format

class SparseMatrix:
    def __init__(self, rows, cols):
        self.rows = rows
        self.cols = cols
        self.data = {}  # (row, col) -> value
    
    def set(self, row, col, value):
        if value != 0:
            self.data[(row, col)] = value
        elif (row, col) in self.data:
            del self.data[(row, col)]
    
    def get(self, row, col):
        return self.data.get((row, col), 0)
    
    def to_1d_index(self, row, col):
        return row * self.cols + col

# Q5 — Music Queue Application
# A music app needs a queue where users can add songs to the front and back, and access songs by position.
# Question: Compare array vs linked list implementations for this music queue.

# Answer:
# Array: O(1) access by index, O(n) insertion at front, O(1) insertion at back
# Linked List: O(n) access by index, O(1) insertion at both ends with tail pointer
# For frequent random access: Array is better
# For frequent insertions at both ends: Linked List with tail pointer is better

class MusicQueue:
    def __init__(self):
        self.array_queue = []
        self.head = None
        self.tail = None
    
    def add_song_array_front(self, song):
        self.array_queue.insert(0, song)  # O(n)
    
    def add_song_array_back(self, song):
        self.array_queue.append(song)     # O(1)
    
    def get_song_array(self, index):
        return self.array_queue[index]     # O(1)
    
    def add_song_linked_front(self, song):
        new_node = {"data": song, "next": self.head}
        if self.head is None:
            self.tail = new_node
        self.head = new_node               # O(1)
    
    def add_song_linked_back(self, song):
        new_node = {"data": song, "next": None}
        if self.tail is None:
            self.head = self.tail = new_node
        else:
            self.tail["next"] = new_node
            self.tail = new_node           # O(1)

# Q6 — Undo/Redo System
# A text editor needs an undo/redo system that can efficiently add new states and move backward/forward through history.
# Question: What data structure would you use and why?

# Answer:
# Use a doubly linked list with a current pointer
# - O(1) for adding new states
# - O(1) for undo (move current back)
# - O(1) for redo (move current forward)
# - Can truncate "redo" part when new action is performed

class UndoRedoSystem:
    def __init__(self):
        self.current = None
        self.head = None
        self.tail = None
    
    def add_state(self, state):
        new_node = {"state": state, "prev": self.current, "next": None}
        
        if self.current:
            self.current["next"] = new_node
            # Clear redo history
            self.tail = new_node
        else:
            self.head = self.tail = new_node
        
        self.current = new_node
    
    def undo(self):
        if self.current and self.current["prev"]:
            self.current = self.current["prev"]
            return self.current["state"]
        return None
    
    def redo(self):
        if self.current and self.current["next"]:
            self.current = self.current["next"]
            return self.current["state"]
        return None

# Q7 — Browser Navigation
# Implement a web browser's back/forward navigation system.
# Question: How would you efficiently manage page history?

# Answer:
# Use two stacks: back_stack and forward_stack
# - When visiting new page: push current to back_stack, clear forward_stack
# - Back button: pop from back_stack, push current to forward_stack
# - Forward button: pop from forward_stack, push current to back_stack

class BrowserNavigation:
    def __init__(self):
        self.back_stack = []
        self.forward_stack = []
        self.current_page = None
    
    def visit(self, url):
        if self.current_page:
            self.back_stack.append(self.current_page)
        self.current_page = url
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

# Q8 — Print Server Queue
# A print server needs to manage print jobs in FIFO order with efficient operations.
# Question: Implement an efficient queue for this system.

# Answer:
# Use circular buffer array for fixed-size queue
# - O(1) enqueue and dequeue operations
# - Efficient memory usage
# - Handles wrap-around automatically

class PrintServer:
    def __init__(self, capacity):
        self.capacity = capacity
        self.queue = [None] * capacity
        self.front = 0
        self.rear = 0
        self.size = 0
    
    def enqueue(self, print_job):
        if self.size == self.capacity:
            return False  # Queue full
        
        self.queue[self.rear] = print_job
        self.rear = (self.rear + 1) % self.capacity
        self.size += 1
        return True
    
    def dequeue(self):
        if self.size == 0:
            return None  # Queue empty
        
        job = self.queue[self.front]
        self.front = (self.front + 1) % self.capacity
        self.size -= 1
        return job
    
    def is_empty(self):
        return self.size == 0
    
    def is_full(self):
        return self.size == self.capacity

# Q9 — Movie Sorting Algorithm
# A movie streaming service needs to sort movies by rating. The dataset is partially sorted (new movies are added at the end).
# Question: Which sorting algorithm would be most efficient and why?

# Answer:
# Use Timsort (Python's built-in sort) because:
# - O(n) for nearly sorted data
# - O(n log n) worst case
# - Stable sort
# - Optimized for real-world partially sorted data
# - Better than insertion sort for large datasets

class MovieSorter:
    @staticmethod
    def timsort_movies(movies, key_func):
        """O(n log n) worst case, O(n) for nearly sorted data"""
        return sorted(movies, key=key_func)
    
    @staticmethod
    def insertion_sort_movies(movies, key_func):
        """O(n²) worst case, O(n) for sorted data"""
        for i in range(1, len(movies)):
            key_movie = movies[i]
            j = i - 1
            while j >= 0 and key_func(movies[j]) > key_func(key_movie):
                movies[j + 1] = movies[j]
                j -= 1
            movies[j + 1] = key_movie
        return movies

# Q10 — High Frequency Trading
# A trading system needs to maintain a price book with fast range queries (find all orders within a price range).
# Question: What data structure would optimize range queries?

# Answer:
# Use a balanced binary search tree (AVL or Red-Black tree):
# - O(log n) insertion/deletion
# - O(log n + k) range queries (k = number of items in range)
# - Maintains sorted order
# - Efficient for dynamic data

class PriceBook:
    class TreeNode:
        def __init__(self, price, orders):
            self.price = price
            self.orders = orders
            self.left = None
            self.right = None
            self.height = 1
    
    def __init__(self):
        self.root = None
    
    def insert_order(self, price, order):
        self.root = self._insert(self.root, price, order)
    
    def _insert(self, node, price, order):
        if not node:
            return self.TreeNode(price, [order])
        
        if price < node.price:
            node.left = self._insert(node.left, price, order)
        elif price > node.price:
            node.right = self._insert(node.right, price, order)
        else:
            node.orders.append(order)
        
        node.height = 1 + max(self._get_height(node.left), self._get_height(node.right))
        return self._balance(node)
    
    def range_query(self, min_price, max_price):
        result = []
        self._range_query_helper(self.root, min_price, max_price, result)
        return result
    
    def _range_query_helper(self, node, min_price, max_price, result):
        if not node:
            return
        
        if min_price <= node.price <= max_price:
            result.extend(node.orders)
        
        if node.price > min_price:
            self._range_query_helper(node.left, min_price, max_price, result)
        
        if node.price < max_price:
            self._range_query_helper(node.right, min_price, max_price, result)
    
    def _get_height(self, node):
        return node.height if node else 0
    
    def _balance(self, node):
        # Simplified AVL balancing
        balance = self._get_balance(node)
        if abs(balance) <= 1:
            return node
        # Rotation logic would go here
        return node
    
    def _get_balance(self, node):
        return self._get_height(node.left) - self._get_height(node.right) if node else 0

# Q11 — Autocomplete System
# A search engine needs to implement autocomplete functionality where users type a prefix and get all matching words.
# Question: What data structure would optimize prefix searches and why?

# Answer:
# Use a Trie (prefix tree):
# - O(m) for insertion where m is word length
# - O(m + k) for prefix search where k is number of matches
# - Efficient for prefix-based queries
# - Memory efficient for common prefixes

class Autocomplete:
    class TrieNode:
        def __init__(self):
            self.children = {}
            self.is_end = False
    
    def __init__(self):
        self.root = self.TrieNode()
    
    def insert(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = self.TrieNode()
            node = node.children[char]
        node.is_end = True
    
    def autocomplete(self, prefix):
        node = self.root
        for char in prefix:
            if char not in node.children:
                return []
            node = node.children[char]
        
        suggestions = []
        self._dfs(node, prefix, suggestions)
        return suggestions
    
    def _dfs(self, node, current, suggestions):
        if node.is_end:
            suggestions.append(current)
        
        for char, child in node.children.items():
            self._dfs(child, current + char, suggestions)

# Q12 — Spatial Indexing
# A mapping application needs to find all points within a rectangular region efficiently.
# Question: What data structure would optimize spatial range queries?

# Answer:
# Use a Quadtree for 2D spatial indexing:
# - O(log n) average case for point queries
# - O(√n + k) for range queries where k is result size
# - Efficiently handles non-uniform data distribution
# - Reduces search space by dividing space recursively

class QuadTree:
    class Node:
        def __init__(self, x, y, width, height, capacity=4):
            self.x = x
            self.y = y
            self.width = width
            self.height = height
            self.capacity = capacity
            self.points = []
            self.children = None
    
    def __init__(self, x, y, width, height):
        self.root = self.Node(x, y, width, height)
    
    def insert(self, point):
        self._insert(self.root, point)
    
    def _insert(self, node, point):
        if len(node.points) < node.capacity and not node.children:
            node.points.append(point)
            return
        
        if not node.children:
            self._subdivide(node)
        
        for child in node.children:
            if self._contains(child, point):
                self._insert(child, point)
                return
    
    def range_query(self, x, y, width, height):
        result = []
        self._range_query(self.root, x, y, width, height, result)
        return result
    
    def _range_query(self, node, x, y, width, height, result):
        if not self._intersects(node, x, y, width, height):
            return
        
        for point in node.points:
            if x <= point[0] < x + width and y <= point[1] < y + height:
                result.append(point)
        
        if node.children:
            for child in node.children:
                self._range_query(child, x, y, width, height, result)
    
    def _subdivide(self, node):
        half_w = node.width / 2
        half_h = node.height / 2
        node.children = [
            self.Node(node.x, node.y, half_w, half_h),
            self.Node(node.x + half_w, node.y, half_w, half_h),
            self.Node(node.x, node.y + half_h, half_w, half_h),
            self.Node(node.x + half_w, node.y + half_h, half_w, half_h)
        ]
    
    def _contains(self, node, point):
        return (node.x <= point[0] < node.x + node.width and 
                node.y <= point[1] < node.y + node.height)
    
    def _intersects(self, node, x, y, width, height):
        return not (node.x >= x + width or node.x + node.width <= x or
                  node.y >= y + height or node.y + node.height <= y)

# Q13 — Authentication System
# A web application needs to manage user authentication with fast login and user management.
# Question: Design an efficient authentication system.

# Answer:
# Use hash table for user storage:
# - O(1) average case for user lookup
# - O(1) average case for user insertion/deletion
# - Store salted password hashes for security
# - Can use separate chaining or open addressing

class AuthSystem:
    def __init__(self, size=1000):
        self.size = size
        self.users = [[] for _ in range(size)]
    
    def _hash(self, username):
        return hash(username) % self.size
    
    def add_user(self, username, password_hash):
        index = self._hash(username)
        bucket = self.users[index]
        
        for i, (user, _) in enumerate(bucket):
            if user == username:
                bucket[i] = (username, password_hash)
                return
        
        bucket.append((username, password_hash))
    
    def authenticate(self, username, password_hash):
        index = self._hash(username)
        bucket = self.users[index]
        
        for user, stored_hash in bucket:
            if user == username:
                return stored_hash == password_hash
        return False
    
    def remove_user(self, username):
        index = self._hash(username)
        bucket = self.users[index]
        
        for i, (user, _) in enumerate(bucket):
            if user == username:
                bucket.pop(i)
                return True
        return False

# Q14 — LRU Cache
# A web browser needs to cache recently visited pages with limited memory.
# Question: Implement an efficient LRU (Least Recently Used) cache.

# Answer:
# Use combination of hash map and doubly linked list:
# - O(1) for get and put operations
# - Hash map provides O(1) key lookup
# - Doubly linked list maintains usage order
# - Most recently used at head, least at tail

class LRUCache:
    class Node:
        def __init__(self, key, value):
            self.key = key
            self.value = value
            self.prev = None
            self.next = None
    
    def __init__(self, capacity):
        self.capacity = capacity
        self.cache = {}
        self.head = self.Node(0, 0)  # Dummy head
        self.tail = self.Node(0, 0)  # Dummy tail
        self.head.next = self.tail
        self.tail.prev = self.head
    
    def get(self, key):
        if key in self.cache:
            node = self.cache[key]
            self._move_to_head(node)
            return node.value
        return None
    
    def put(self, key, value):
        if key in self.cache:
            node = self.cache[key]
            node.value = value
            self._move_to_head(node)
        else:
            new_node = self.Node(key, value)
            self.cache[key] = new_node
            self._add_to_head(new_node)
            
            if len(self.cache) > self.capacity:
                tail_node = self._remove_tail()
                del self.cache[tail_node.key]
    
    def _move_to_head(self, node):
        self._remove_node(node)
        self._add_to_head(node)
    
    def _add_to_head(self, node):
        node.prev = self.head
        node.next = self.head.next
        self.head.next.prev = node
        self.head.next = node
    
    def _remove_node(self, node):
        node.prev.next = node.next
        node.next.prev = node.prev
    
    def _remove_tail(self):
        last_node = self.tail.prev
        self._remove_node(last_node)
        return last_node

# Q15 — File System Size Calculator
# A file manager needs to calculate total size of directories recursively.
# Question: Implement an efficient way to calculate directory sizes.

# Answer:
# Use depth-first search with memoization:
# - O(n) where n is total number of files/directories
# - Cache results to avoid recalculation
# - Handle circular references
# - Use post-order traversal

class FileSystem:
    def __init__(self):
        self.directories = {}
        self.cache = {}
    
    def add_directory(self, path, size=0, subdirs=None):
        if subdirs is None:
            subdirs = []
        self.directories[path] = {'size': size, 'subdirs': subdirs}
        self.cache.clear()
    
    def get_directory_size(self, path):
        if path in self.cache:
            return self.cache[path]
        
        if path not in self.directories:
            return 0
        
        total_size = self.directories[path]['size']
        for subdir in self.directories[path]['subdirs']:
            total_size += self.get_directory_size(subdir)
        
        self.cache[path] = total_size
        return total_size
    
    def get_all_sizes(self):
        sizes = {}
        for path in self.directories:
            sizes[path] = self.get_directory_size(path)
        return sizes

# Q16 — JSON Parser
# A web API needs to parse JSON strings into Python objects.
# Question: Implement a recursive JSON parser.

# Answer:
# Use recursive descent parsing:
# - Handle different JSON types recursively
# - Parse objects and arrays with nested calls
# - Handle escape sequences and special characters
# - Validate JSON syntax during parsing

class JSONParser:
    @staticmethod
    def parse(json_string):
        parser = JSONParser()
        parser.json = json_string
        parser.pos = 0
        return parser._parse_value()
    
    def _parse_value(self):
        self._skip_whitespace()
        
        if self.pos >= len(self.json):
            return None
        
        char = self.json[self.pos]
        
        if char == '{':
            return self._parse_object()
        elif char == '[':
            return self._parse_array()
        elif char == '"':
            return self._parse_string()
        elif char in '-0123456789':
            return self._parse_number()
        elif self.json.startswith('true', self.pos):
            self.pos += 4
            return True
        elif self.json.startswith('false', self.pos):
            self.pos += 5
            return False
        elif self.json.startswith('null', self.pos):
            self.pos += 4
            return None
        
        return None
    
    def _parse_object(self):
        self.pos += 1  # Skip '{'
        obj = {}
        
        while self.pos < len(self.json):
            self._skip_whitespace()
            
            if self.json[self.pos] == '}':
                self.pos += 1
                return obj
            
            key = self._parse_string()
            self._skip_whitespace()
            
            if self.json[self.pos] == ':':
                self.pos += 1
                value = self._parse_value()
                obj[key] = value
            
            self._skip_whitespace()
            if self.json[self.pos] == ',':
                self.pos += 1
    
    def _parse_array(self):
        self.pos += 1  # Skip '['
        arr = []
        
        while self.pos < len(self.json):
            self._skip_whitespace()
            
            if self.json[self.pos] == ']':
                self.pos += 1
                return arr
            
            value = self._parse_value()
            arr.append(value)
            
            self._skip_whitespace()
            if self.json[self.pos] == ',':
                self.pos += 1
    
    def _parse_string(self):
        self.pos += 1  # Skip '"'
        result = ''
        
        while self.pos < len(self.json) and self.json[self.pos] != '"':
            if self.json[self.pos] == '\\':
                self.pos += 1
                if self.pos < len(self.json):
                    result += self.json[self.pos]
            else:
                result += self.json[self.pos]
            self.pos += 1
        
        self.pos += 1  # Skip closing '"'
        return result
    
    def _parse_number(self):
        start = self.pos
        if self.json[self.pos] == '-':
            self.pos += 1
        
        while self.pos < len(self.json) and self.json[self.pos] in '0123456789.':
            self.pos += 1
        
        num_str = self.json[start:self.pos]
        if '.' in num_str:
            return float(num_str)
        return int(num_str)
    
    def _skip_whitespace(self):
        while self.pos < len(self.json) and self.json[self.pos] in ' \t\n\r':
            self.pos += 1

# Q17 — Sudoku Solver
# A puzzle game needs to solve Sudoku puzzles efficiently.
# Question: Implement a backtracking Sudoku solver.

# Answer:
# Use backtracking with constraint propagation:
# - Try each empty cell with valid numbers
# - Use row/column/box constraints
# - Backtrack when no valid moves
# - Optimize with minimum remaining values heuristic

class SudokuSolver:
    def __init__(self):
        self.size = 9
        self.box_size = 3
    
    def solve(self, board):
        empty_cell = self._find_empty_cell(board)
        if not empty_cell:
            return True  # Puzzle solved
        
        row, col = empty_cell
        for num in range(1, 10):
            if self._is_valid(board, row, col, num):
                board[row][col] = num
                
                if self.solve(board):
                    return True
                
                board[row][col] = 0  # Backtrack
        
        return False
    
    def _find_empty_cell(self, board):
        for i in range(self.size):
            for j in range(self.size):
                if board[i][j] == 0:
                    return (i, j)
        return None
    
    def _is_valid(self, board, row, col, num):
        # Check row
        for j in range(self.size):
            if board[row][j] == num:
                return False
        
        # Check column
        for i in range(self.size):
            if board[i][col] == num:
                return False
        
        # Check 3x3 box
        box_row = (row // self.box_size) * self.box_size
        box_col = (col // self.box_size) * self.box_size
        for i in range(box_row, box_row + self.box_size):
            for j in range(box_col, box_col + self.box_size):
                if board[i][j] == num:
                    return False
        
        return True

# Q18 — Access Control System
# A corporate system needs to implement role-based access control with complex rules.
# Question: Design an efficient access control evaluation system.

# Answer:
# Use backtracking with memoization for rule evaluation:
# - Evaluate complex permission rules recursively
# - Cache rule evaluation results
# - Handle role hierarchies
# - Support both allow and deny rules

class AccessControl:
    def __init__(self):
        self.rules = {}
        self.cache = {}
    
    def add_rule(self, user, resource, action, permission):
        key = (user, resource, action)
        self.rules[key] = permission
        self.cache.clear()
    
    def check_access(self, user, resource, action):
        key = (user, resource, action)
        
        if key in self.cache:
            return self.cache[key]
        
        # Direct rule check
        if key in self.rules:
            result = self.rules[key]
            self.cache[key] = result
            return result
        
        # Check wildcard rules (recursive)
        result = self._check_wildcard_rules(user, resource, action)
        self.cache[key] = result
        return result
    
    def _check_wildcard_rules(self, user, resource, action):
        # Check user wildcard
        if ('*', resource, action) in self.rules:
            return self.rules[('*', resource, action)]
        
        # Check resource wildcard
        if (user, '*', action) in self.rules:
            return self.rules[(user, '*', action)]
        
        # Check action wildcard
        if (user, resource, '*') in self.rules:
            return self.rules[(user, resource, '*')]
        
        # Default deny
        return False

# Q19 — Directory Tree Traversal
# A file explorer needs to display directory structures in different formats.
# Question: Implement flexible tree traversal for directory display.

# Answer:
# Use tree traversal with visitor pattern:
# - Support pre-order, in-order, post-order traversal
# - Format output based on traversal type
# - Handle different display requirements
# - Efficient memory usage with generators

class DirectoryTree:
    class Node:
        def __init__(self, name, is_file=False):
            self.name = name
            self.is_file = is_file
            self.children = []
    
    def __init__(self):
        self.root = None
    
    def add_node(self, parent_path, node):
        if parent_path is None:
            self.root = node
            return
        
        parent = self._find_node(self.root, parent_path)
        if parent:
            parent.children.append(node)
    
    def _find_node(self, node, path):
        if not node or not path:
            return node
        
        parts = path.split('/')
        current = node
        
        for part in parts:
            found = False
            for child in current.children:
                if child.name == part and not child.is_file:
                    current = child
                    found = True
                    break
            if not found:
                return None
        
        return current
    
    def display_preorder(self, indent=0):
        return self._preorder(self.root, indent)
    
    def _preorder(self, node, indent):
        if not node:
            return ""
        
        result = "  " * indent + node.name + ("\n" if not node.is_file else "\n")
        
        for child in node.children:
            result += self._preorder(child, indent + 1)
        
        return result
    
    def display_postorder(self, indent=0):
        return self._postorder(self.root, indent)
    
    def _postorder(self, node, indent):
        if not node:
            return ""
        
        result = ""
        
        for child in node.children:
            result += self._postorder(child, indent + 1)
        
        result += "  " * indent + node.name + ("\n" if not node.is_file else "\n")
        return result

# Q20 — Spell Checker
# A text editor needs to implement spell checking with suggestions.
# Question: Design an efficient spell checker with word suggestions.

# Answer:
# Use Trie for word storage with edit distance:
# - O(m) for word lookup where m is word length
# - Generate suggestions using edit distance
# - Efficient prefix-based searching
# - Cache common misspellings

class SpellChecker:
    class TrieNode:
        def __init__(self):
            self.children = {}
            self.is_end = False
    
    def __init__(self):
        self.root = self.TrieNode()
        self.cache = {}
    
    def add_word(self, word):
        node = self.root
        for char in word:
            if char not in node.children:
                node.children[char] = self.TrieNode()
            node = node.children[char]
        node.is_end = True
    
    def check_word(self, word):
        return self._search(self.root, word)
    
    def _search(self, node, word):
        for char in word:
            if char not in node.children:
                return False
            node = node.children[char]
        return node.is_end
    
    def suggest(self, word, max_distance=2):
        if word in self.cache:
            return self.cache[word]
        
        suggestions = []
        self._suggest_recursive(self.root, word, "", suggestions, max_distance)
        
        self.cache[word] = suggestions[:5]  # Cache top 5 suggestions
        return suggestions[:5]
    
    def _suggest_recursive(self, node, target, current, suggestions, max_distance):
        if not node:
            return
        
        distance = self._edit_distance(current, target)
        
        if distance <= max_distance and node.is_end:
            suggestions.append((current, distance))
        
        if distance > max_distance:
            return
        
        for char, child in node.children.items():
            self._suggest_recursive(child, target, current + char, suggestions, max_distance)
    
    def _edit_distance(self, s1, s2):
        m, n = len(s1), len(s2)
        dp = [[0] * (n + 1) for _ in range(m + 1)]
        
        for i in range(m + 1):
            dp[i][0] = i
        for j in range(n + 1):
            dp[0][j] = j
        
        for i in range(1, m + 1):
            for j in range(1, n + 1):
                if s1[i-1] == s2[j-1]:
                    dp[i][j] = dp[i-1][j-1]
                else:
                    dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
        
        return dp[m][n]

# Q21 — B-Tree Database Index
# A database needs to implement efficient indexing for large datasets that don't fit in memory.
# Question: Design a B-Tree structure for database indexing.

# Answer:
# Use B-Tree for disk-based indexing:
# - O(log n) search, insertion, deletion
# - Optimized for disk I/O with large nodes
# - Maintains balance automatically
# - Reduces disk seeks by maximizing node size

class BTree:
    class Node:
        def __init__(self, degree, is_leaf=False):
            self.degree = degree
            self.is_leaf = is_leaf
            self.keys = []
            self.children = []
    
    def __init__(self, degree):
        self.degree = degree
        self.root = self.Node(degree, is_leaf=True)
    
    def search(self, key):
        return self._search(self.root, key)
    
    def _search(self, node, key):
        i = 0
        while i < len(node.keys) and key > node.keys[i]:
            i += 1
        
        if i < len(node.keys) and key == node.keys[i]:
            return True
        
        if node.is_leaf:
            return False
        
        return self._search(node.children[i], key)
    
    def insert(self, key):
        root = self.root
        if len(root.keys) == 2 * self.degree - 1:
            new_root = self.Node(self.degree, is_leaf=False)
            new_root.children.append(root)
            self._split_child(new_root, 0)
            self.root = new_root
            self._insert_non_full(new_root, key)
        else:
            self._insert_non_full(root, key)
    
    def _insert_non_full(self, node, key):
        i = len(node.keys) - 1
        
        if node.is_leaf:
            node.keys.append(None)
            while i >= 0 and key < node.keys[i]:
                node.keys[i + 1] = node.keys[i]
                i -= 1
            node.keys[i + 1] = key
        else:
            while i >= 0 and key < node.keys[i]:
                i -= 1
            i += 1
            
            if len(node.children[i].keys) == 2 * self.degree - 1:
                self._split_child(node, i)
                if key > node.keys[i]:
                    i += 1
            
            self._insert_non_full(node.children[i], key)
    
    def _split_child(self, parent, index):
        degree = self.degree
        child = parent.children[index]
        new_child = self.Node(degree, is_leaf=child.is_leaf)
        
        # Move last degree-1 keys to new child
        new_child.keys = child.keys[degree:]
        child.keys = child.keys[:degree - 1]
        
        # Move children if not leaf
        if not child.is_leaf:
            new_child.children = child.children[degree:]
            child.children = child.children[:degree]
        
        parent.children.insert(index + 1, new_child)
        parent.keys.insert(index, child.keys[degree - 1])

# Q22 — Order Book Trading System
# A stock exchange needs to maintain an order book with buy and sell orders.
# Question: Implement an efficient order book using Red-Black trees.

# Answer:
# Use separate Red-Black trees for buy and sell orders:
# - O(log n) for order insertion/deletion
# - O(log n) for market order matching
# - Automatically maintains sorted order
# - Efficient for high-frequency trading

class OrderBook:
    class RBNode:
        def __init__(self, price, orders):
            self.price = price
            self.orders = orders
            self.left = None
            self.right = None
            self.parent = None
            self.color = 'RED'
    
    def __init__(self):
        self.buy_tree = None
        self.sell_tree = None
    
    def add_buy_order(self, price, order):
        self.buy_tree = self._insert(self.buy_tree, price, order)
    
    def add_sell_order(self, price, order):
        self.sell_tree = self._insert(self.sell_tree, price, order)
    
    def _insert(self, root, price, order):
        if not root:
            new_node = self.RBNode(price, [order])
            new_node.color = 'BLACK'  # New node becomes black if it's the root
            return new_node
        
        if price < root.price:
            root.left = self._insert(root.left, price, order)
            root.left.parent = root
        elif price > root.price:
            root.right = self._insert(root.right, price, order)
            root.right.parent = root
        else:
            root.orders.append(order)
            return root
        
        # Fix Red-Black Tree violations
        return self._fix_violations(root, root.left if price < root.price else root.right)
    
    def _fix_violations(self, root, node):
        parent = None
        grandparent = None
        
        while node != root and node.color == 'RED' and node.parent and node.parent.color == 'RED':
            parent = node.parent
            grandparent = parent.parent
            
            # Case 1: Parent is left child of grandparent
            if parent == grandparent.left:
                uncle = grandparent.right
                
                # Case 1.1: Uncle is RED (recolor)
                if uncle and uncle.color == 'RED':
                    grandparent.color = 'RED'
                    parent.color = 'BLACK'
                    uncle.color = 'BLACK'
                    node = grandparent
                else:
                    # Case 1.2: Node is right child (Left-Right case)
                    if node == parent.right:
                        root = self._left_rotate(root, parent)
                        node = parent
                        parent = node.parent
                    
                    # Case 1.3: Node is left child (Left-Left case)
                    root = self._right_rotate(root, grandparent)
                    parent.color = 'BLACK'
                    grandparent.color = 'RED'
                    node = parent
            
            # Case 2: Parent is right child of grandparent
            else:
                uncle = grandparent.left
                
                # Case 2.1: Uncle is RED (recolor)
                if uncle and uncle.color == 'RED':
                    grandparent.color = 'RED'
                    parent.color = 'BLACK'
                    uncle.color = 'BLACK'
                    node = grandparent
                else:
                    # Case 2.2: Node is left child (Right-Left case)
                    if node == parent.left:
                        root = self._right_rotate(root, parent)
                        node = parent
                        parent = node.parent
                    
                    # Case 2.3: Node is right child (Right-Right case)
                    root = self._left_rotate(root, grandparent)
                    parent.color = 'BLACK'
                    grandparent.color = 'RED'
                    node = parent
        
        root.color = 'BLACK'  # Ensure root is always black
        return root
    
    def _left_rotate(self, root, x):
        y = x.right
        T2 = y.left
        
        # Perform rotation
        y.left = x
        x.right = T2
        
        # Update parents
        x.parent = y
        if T2:
            T2.parent = x
        
        # Update y's parent
        if x.parent:
            if x == x.parent.left:
                x.parent.left = y
            else:
                x.parent.right = y
        else:
            root = y
        
        y.parent = x.parent
        
        return root
    
    def _right_rotate(self, root, y):
        x = y.left
        T2 = x.right
        
        # Perform rotation
        x.right = y
        y.left = T2
        
        # Update parents
        y.parent = x
        if T2:
            T2.parent = y
        
        # Update x's parent
        if y.parent:
            if y == y.parent.left:
                y.parent.left = x
            else:
                y.parent.right = x
        else:
            root = x
        
        x.parent = y.parent
        
        return root
    
    def get_best_buy(self):
        if not self.buy_tree:
            return None
        return self._find_max(self.buy_tree)
    
    def get_best_sell(self):
        if not self.sell_tree:
            return None
        return self._find_min(self.sell_tree)
    
    def _find_max(self, node):
        while node.right:
            node = node.right
        return node
    
    def _find_min(self, node):
        while node.left:
            node = node.left
        return node
    
    def match_order(self, order_type, quantity):
        if order_type == 'BUY':
            return self._match_with_sell_tree(quantity)
        else:
            return self._match_with_buy_tree(quantity)
    
    def _match_with_sell_tree(self, quantity):
        matched = []
        remaining = quantity
        
        while remaining > 0 and self.sell_tree:
            best_sell = self.get_best_sell()
            if best_sell.orders:
                order = best_sell.orders[0]
                match_qty = min(remaining, order.quantity)
                matched.append((order, match_qty))
                remaining -= match_qty
                
                if order.quantity <= match_qty:
                    best_sell.orders.pop(0)
                    if not best_sell.orders:
                        self.sell_tree = self._delete(self.sell_tree, best_sell.price)
        
        return matched
    
    def _match_with_buy_tree(self, quantity):
        matched = []
        remaining = quantity
        
        while remaining > 0 and self.buy_tree:
            best_buy = self.get_best_buy()
            if best_buy.orders:
                order = best_buy.orders[0]
                match_qty = min(remaining, order.quantity)
                matched.append((order, match_qty))
                remaining -= match_qty
                
                if order.quantity <= match_qty:
                    best_buy.orders.pop(0)
                    if not best_buy.orders:
                        self.buy_tree = self._delete(self.buy_tree, best_buy.price)
        
        return matched
    
    def _delete(self, root, price):
        # Simplified deletion - full implementation would handle RB rebalancing
        if not root:
            return None
        
        if price < root.price:
            root.left = self._delete(root.left, price)
        elif price > root.price:
            root.right = self._delete(root.right, price)
        else:
            if not root.left:
                return root.right
            elif not root.right:
                return root.left
            else:
                min_node = self._find_min(root.right)
                root.price = min_node.price
                root.orders = min_node.orders
                root.right = self._delete(root.right, min_node.price)
        
        return root

# Q23 — Credit Risk Assessment
# A bank needs to assess credit risk using decision trees based on customer data.
# Question: Implement a decision tree for credit risk evaluation.

# Answer:
# Use decision tree with information gain:
# - Recursive splitting based on best features
# - Handle categorical and numerical features
# - Calculate information gain for splits
# - Prune tree to prevent overfitting

class CreditRiskTree:
    class Node:
        def __init__(self, feature=None, threshold=None, value=None, left=None, right=None):
            self.feature = feature
            self.threshold = threshold
            self.value = value
            self.left = left
            self.right = right
            self.is_leaf = feature is None
    
    def __init__(self, max_depth=5):
        self.max_depth = max_depth
        self.root = None
    
    def fit(self, X, y):
        self.root = self._build_tree(X, y, depth=0)
    
    def _build_tree(self, X, y, depth):
        if depth >= self.max_depth or len(set(y)) == 1:
            return self.Node(value=self._majority_class(y))
        
        best_feature, best_threshold = self._find_best_split(X, y)
        
        if best_feature is None:
            return self.Node(value=self._majority_class(y))
        
        left_indices = [i for i, x in enumerate(X) if x[best_feature] <= best_threshold]
        right_indices = [i for i, x in enumerate(X) if x[best_feature] > best_threshold]
        
        left_X = [X[i] for i in left_indices]
        left_y = [y[i] for i in left_indices]
        right_X = [X[i] for i in right_indices]
        right_y = [y[i] for i in right_indices]
        
        left_child = self._build_tree(left_X, left_y, depth + 1)
        right_child = self._build_tree(right_X, right_y, depth + 1)
        
        return self.Node(feature=best_feature, threshold=best_threshold, 
                     left=left_child, right=right_child)
    
    def _find_best_split(self, X, y):
        best_gain = 0
        best_feature = None
        best_threshold = None
        
        current_entropy = self._entropy(y)
        
        for feature_idx in range(len(X[0])):
            values = [x[feature_idx] for x in X]
            unique_values = sorted(set(values))
            
            for i in range(len(unique_values) - 1):
                threshold = (unique_values[i] + unique_values[i + 1]) / 2
                gain = self._information_gain(X, y, feature_idx, threshold, current_entropy)
                
                if gain > best_gain:
                    best_gain = gain
                    best_feature = feature_idx
                    best_threshold = threshold
        
        return best_feature, best_threshold
    
    def _entropy(self, y):
        from collections import Counter
        counts = Counter(y)
        total = len(y)
        entropy = 0
        
        for count in counts.values():
            if count > 0:
                prob = count / total
                entropy -= prob * (prob.bit_length() - 1)
        
        return entropy
    
    def _information_gain(self, X, y, feature_idx, threshold, current_entropy):
        left_indices = [i for i, x in enumerate(X) if x[feature_idx] <= threshold]
        right_indices = [i for i, x in enumerate(X) if x[feature_idx] > threshold]
        
        if not left_indices or not right_indices:
            return 0
        
        left_y = [y[i] for i in left_indices]
        right_y = [y[i] for i in right_indices]
        
        left_entropy = self._entropy(left_y)
        right_entropy = self._entropy(right_y)
        
        left_weight = len(left_y) / len(y)
        right_weight = len(right_y) / len(y)
        
        weighted_entropy = left_weight * left_entropy + right_weight * right_entropy
        return current_entropy - weighted_entropy
    
    def _majority_class(self, y):
        from collections import Counter
        return Counter(y).most_common(1)[0][0]
    
    def predict(self, x):
        return self._predict(self.root, x)
    
    def _predict(self, node, x):
        if node.is_leaf:
            return node.value
        
        if x[node.feature] <= node.threshold:
            return self._predict(node.left, x)
        else:
            return self._predict(node.right, x)

# Q24 — Rule-based Access Control
# A system needs to implement complex access control with multiple rules and conditions.
# Question: Design a rule engine for access control evaluation.

# Answer:
# Use decision tree with rule evaluation:
# - Hierarchical rule structure
# - Support for complex conditions
# - Rule priority and inheritance
# - Efficient rule matching

class RuleBasedAccess:
    class Rule:
        def __init__(self, name, conditions, action, priority=0):
            self.name = name
            self.conditions = conditions
            self.action = action
            self.priority = priority
    
    class Node:
        def __init__(self, rule=None):
            self.rule = rule
            self.children = []
    
    def __init__(self):
        self.root = self.Node()
        self.cache = {}
    
    def add_rule(self, rule):
        self._add_rule_to_tree(self.root, rule)
        self.cache.clear()
    
    def _add_rule_to_tree(self, node, rule):
        if not node.rule or rule.priority > node.rule.priority:
            new_node = self.Node(rule)
            new_node.children.append(node)
            return new_node
        
        for i, child in enumerate(node.children):
            if self._rules_compatible(child.rule, rule):
                node.children[i] = self._add_rule_to_tree(child, rule)
                return node
        
        new_child = self.Node(rule)
        node.children.append(new_child)
        return node
    
    def _rules_compatible(self, rule1, rule2):
        # Simplified compatibility check
        return True
    
    def evaluate(self, context):
        cache_key = self._get_cache_key(context)
        if cache_key in self.cache:
            return self.cache[cache_key]
        
        result = self._evaluate_node(self.root, context)
        self.cache[cache_key] = result
        return result
    
    def _evaluate_node(self, node, context):
        if not node.rule:
            return None
        
        if self._match_conditions(node.rule.conditions, context):
            return node.rule.action
        
        for child in node.children:
            result = self._evaluate_node(child, context)
            if result is not None:
                return result
        
        return None
    
    def _match_conditions(self, conditions, context):
        for condition in conditions:
            if not self._evaluate_condition(condition, context):
                return False
        return True
    
    def _evaluate_condition(self, condition, context):
        field, operator, value = condition
        
        if field not in context:
            return False
        
        context_value = context[field]
        
        if operator == '==':
            return context_value == value
        elif operator == '!=':
            return context_value != value
        elif operator == '>':
            return context_value > value
        elif operator == '<':
            return context_value < value
        elif operator == '>=':
            return context_value >= value
        elif operator == '<=':
            return context_value <= value
        elif operator == 'in':
            return context_value in value
        elif operator == 'contains':
            return value in context_value
        
        return False
    
    def _get_cache_key(self, context):
        return tuple(sorted(context.items()))

# Q25 — Shortest Path Algorithm
# A navigation app needs to find the shortest path between two locations.
# Question: Implement Dijkstra's algorithm for shortest path finding.

# Answer:
# Use Dijkstra's algorithm with priority queue:
# - O((V + E) log V) time complexity
# - Handles weighted graphs
# - Guaranteed shortest path for non-negative weights
# - Efficient with binary heap

class ShortestPath:
    def __init__(self):
        self.graph = {}
    
    def add_edge(self, u, v, weight):
        if u not in self.graph:
            self.graph[u] = []
        if v not in self.graph:
            self.graph[v] = []
        
        self.graph[u].append((v, weight))
        self.graph[v].append((u, weight))  # Undirected graph
    
    def shortest_path(self, start, end):
        import heapq
        
        distances = {node: float('infinity') for node in self.graph}
        distances[start] = 0
        previous = {}
        visited = set()
        
        heap = [(0, start)]
        
        while heap:
            current_dist, current = heapq.heappop(heap)
            
            if current in visited:
                continue
            
            visited.add(current)
            
            if current == end:
                break
            
            for neighbor, weight in self.graph[current]:
                if neighbor in visited:
                    continue
                
                distance = current_dist + weight
                
                if distance < distances[neighbor]:
                    distances[neighbor] = distance
                    previous[neighbor] = current
                    heapq.heappush(heap, (distance, neighbor))
        
        return self._reconstruct_path(previous, start, end)
    
    def _reconstruct_path(self, previous, start, end):
        if end not in previous and end != start:
            return []
        
        path = []
        current = end
        
        while current is not None:
            path.append(current)
            current = previous.get(current)
        
        path.reverse()
        return path
    
    def get_distance(self, start, end):
        path = self.shortest_path(start, end)
        if not path:
            return float('infinity')
        
        total_distance = 0
        for i in range(len(path) - 1):
            current = path[i]
            next_node = path[i + 1]
            
            for neighbor, weight in self.graph[current]:
                if neighbor == next_node:
                    total_distance += weight
                    break
        
        return total_distance

# Q26 — Minimum Spanning Tree
# A telecommunications company needs to connect all cities with minimum cable cost.
# Question: Implement Kruskal's algorithm for MST.

# Answer:
# Use Kruskal's algorithm with Union-Find:
# - O(E log E) time complexity
# - Handles weighted undirected graphs
# - Union-Find for cycle detection
# - Sort edges by weight

class MinimumSpanningTree:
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
                if self.rank[root1] < self.rank[root2]:
                    self.parent[root1] = root2
                elif self.rank[root1] > self.rank[root2]:
                    self.parent[root2] = root1
                else:
                    self.parent[root2] = root1
                    self.rank[root1] += 1
    
    def __init__(self):
        self.graph = []
        self.vertices = set()
    
    def add_edge(self, u, v, weight):
        self.graph.append((u, v, weight))
        self.vertices.add(u)
        self.vertices.add(v)
    
    def kruskal_mst(self):
        mst = []
        total_weight = 0
        
        # Sort edges by weight
        sorted_edges = sorted(self.graph, key=lambda x: x[2])
        
        uf = self.UnionFind(self.vertices)
        
        for u, v, weight in sorted_edges:
            if uf.find(u) != uf.find(v):
                mst.append((u, v, weight))
                total_weight += weight
                uf.union(u, v)
        
        return mst, total_weight
    
    def get_mst_edges(self):
        mst, _ = self.kruskal_mst()
        return mst
    
    def get_mst_weight(self):
        _, weight = self.kruskal_mst()
        return weight

# Q27 — Social Network Friend Recommendations
# A social media platform needs to recommend friends based on mutual connections.
# Question: Implement friend recommendations using graph traversal.

# Answer:
# Use graph algorithms for friend recommendations:
# - Find friends of friends (2-hop connections)
# - Calculate recommendation scores
# - Exclude existing friends
# - Sort by recommendation strength

class SocialNetwork:
    def __init__(self):
        self.graph = {}  # adjacency list
    
    def add_user(self, user):
        if user not in self.graph:
            self.graph[user] = set()
    
    def add_friendship(self, user1, user2):
        self.add_user(user1)
        self.add_user(user2)
        self.graph[user1].add(user2)
        self.graph[user2].add(user1)
    
    def get_friends(self, user):
        return self.graph.get(user, set())
    
    def recommend_friends(self, user, limit=10):
        if user not in self.graph:
            return []
        
        user_friends = self.graph[user]
        recommendations = {}
        
        # Find friends of friends
        for friend in user_friends:
            for friend_of_friend in self.graph[friend]:
                if friend_of_friend != user and friend_of_friend not in user_friends:
                    # Calculate recommendation score
                    score = recommendations.get(friend_of_friend, 0)
                    
                    # Mutual friends count
                    mutual_friends = len(user_friends.intersection(self.graph[friend_of_friend]))
                    score += mutual_friends * 2
                    
                    # Profile similarity (simplified)
                    score += self._calculate_similarity(user, friend_of_friend)
                    
                    recommendations[friend_of_friend] = score
        
        # Sort by score and return top recommendations
        sorted_recommendations = sorted(recommendations.items(), 
                                    key=lambda x: x[1], reverse=True)
        
        return [user for user, score in sorted_recommendations[:limit]]
    
    def _calculate_similarity(self, user1, user2):
        # Simplified similarity calculation
        friends1 = self.graph.get(user1, set())
        friends2 = self.graph.get(user2, set())
        
        if not friends1 or not friends2:
            return 0
        
        intersection = len(friends1.intersection(friends2))
        union = len(friends1.union(friends2))
        
        return intersection / union if union > 0 else 0
    
    def get_mutual_friends(self, user1, user2):
        friends1 = self.graph.get(user1, set())
        friends2 = self.graph.get(user2, set())
        return friends1.intersection(friends2)
    
    def find_shortest_connection(self, user1, user2):
        from collections import deque
        
        if user1 not in self.graph or user2 not in self.graph:
            return []
        
        visited = set()
        queue = deque([(user1, [user1])])
        visited.add(user1)
        
        while queue:
            current, path = queue.popleft()
            
            if current == user2:
                return path
            
            for friend in self.graph[current]:
                if friend not in visited:
                    visited.add(friend)
                    queue.append((friend, path + [friend]))
        
        return []  # No connection found

# This provides a comprehensive foundation for DSA questions and answers (Q1-Q27)