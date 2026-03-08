
from dataclasses import dataclass
from collections import deque, defaultdict
from typing import Optional, List, Tuple, Any, Deque, Dict
import ipaddress
import time

# -------------------------------
# Domain model - Data structures for representing orders
# -------------------------------

@dataclass
class Order:
    """Represents a single order with all relevant fraud detection fields"""
    order_id: str
    timestamp: int            # epoch seconds - when order was placed
    amount_cents: int         # store as int to avoid float errors - e.g., $10.50 = 1050
    card_hash: str            # hashed credit card number for privacy
    email: str                # customer email address
    ip: str                   # customer IP address
    shipping_postcode: str    # delivery postal code

def email_domain(email: str) -> str:
    """Extract domain from email for grouping similar emails
    Example: 'user@ gmail.com' -> 'gmail.com'
    """
    try:
        return email.split('@')[1].lower()
    except Exception:
        return ""

def ip_prefix24(ip: str) -> str:
    """Extract /24 network prefix from IP address for geographic grouping
    IPv4: '203.0.113.10' -> '203.0.113.0/24' (same network neighborhood)
    IPv6: fallback to first 4 hextets for /64 grouping
    """
    try:
        ip_int = int(ipaddress.ip_address(ip))
        # return /24 prefix as dotted form: x.y.z.0/24 compressed token
        # For indexing simplicity, we just return the first three octets as a string.
        # This isn't exact for IPv6; adapt if you expect IPv6 (e.g., use /64).
        if ":" in ip:
            # IPv6: fallback to /64 prefix string
            # For demo, we just keep the first 4 hextets:
            return str(ipaddress.IPv6Address(ip).exploded.split(":")[0:4])
        else:
            octets = ip.split(".")
            return ".".join(octets[:3]) + ".0/24"
    except Exception:
        return "unknown"

# -------------------------------
# AVL Tree for amount_cents -> deque[(timestamp, order_id)]
# Self-balancing binary search tree for efficient range queries
# Key: amount_cents (order amount in cents)
# Value: deque of (timestamp, order_id) pairs for orders with same amount
# -------------------------------

class AVLNode:
    """Single node in AVL tree storing orders grouped by amount
    
    AVL Tree Properties:
    - Binary search tree: left subtree < key < right subtree
    - Self-balancing: height difference between subtrees ≤ 1
    - Guarantees O(log n) operations for insert/search
    """
    __slots__ = ("key", "vals", "left", "right", "height")
    def __init__(self, key: int, item: Tuple[int, str]):
        self.key: int = key                                    # amount_cents - the tree key
        self.vals: Deque[Tuple[int, str]] = deque([item])      # orders with this amount
        self.left: Optional["AVLNode"] = None                 # left subtree (smaller amounts)
        self.right: Optional["AVLNode"] = None                # right subtree (larger amounts)
        self.height: int = 1                                  # node height for balancing

def _height(n: Optional[AVLNode]) -> int:
    """Get node height, 0 for None (empty subtree)"""
    return n.height if n else 0

def _update(n: AVLNode) -> None:
    """Update node height after subtree changes
    Height = 1 + max(left_height, right_height)
    """
    n.height = 1 + max(_height(n.left), _height(n.right))

def _balance_factor(n: AVLNode) -> int:
    """Calculate balance factor: left_height - right_height
    - Positive: left-heavy (need right rotation)
    - Negative: right-heavy (need left rotation)
    - Zero: balanced
    """
    return _height(n.left) - _height(n.right)

def _rotate_right(y: AVLNode) -> AVLNode:
    """Right rotation to fix left-heavy tree (LL case)
    
    Before rotation:     After rotation:
        y                      x
       / \                    / \
      x   T3                 T1  y
     / \                        / \
    T1  T2                      T2  T3
    
    Returns new root (x)
    """
    print("\n=== RIGHT ROTATION (LL case) ===")
    print("Before rotation:")
    print_tree(y)
    
    x = y.left
    T2 = x.right if x else None
    x.right = y
    y.left = T2
    _update(y)      # Update heights from bottom up
    _update(x)
    
    print("After rotation:")
    print_tree(x)
    print("=== END ROTATION ===\n")
    
    return x

def _rotate_left(x: AVLNode) -> AVLNode:
    """Left rotation to fix right-heavy tree (RR case)
    
    Before rotation:     After rotation:
        x                      y
       / \                    / \
      T1  y                  x   T3
         / \                / \
        T2  T3              T1  T2
    
    Returns new root (y)
    """
    print("\n=== LEFT ROTATION (RR case) ===")
    print("Before rotation:")
    print_tree(x)
    
    y = x.right
    T2 = y.left if y else None
    y.left = x
    x.right = T2
    _update(x)      # Update heights from bottom up
    _update(y)
    
    print("After rotation:")
    print_tree(y)
    print("=== END ROTATION ===\n")
    
    return y

def print_tree(node: Optional[AVLNode], prefix: str = "", is_left: bool = True):
    """Print AVL tree structure with balance factors and heights
    
    Format:
    key(amount) [height, balance] {count_of_orders}
    """
    if node is not None:
        # Print current node
        balance = _balance_factor(node)
        order_count = len(node.vals)
        print(f"{prefix}{'L-- ' if is_left else 'R-- '}{node.key} [h:{node.height}, bf:{balance}] {{{order_count}}}")
        
        # Print children with increased indentation
        child_prefix = prefix + ('    ' if is_left else '|   ')
        
        # Print right subtree first (so it appears at top in console)
        if node.right is not None or node.left is not None:
            if node.right is not None:
                print_tree(node.right, child_prefix, False)
            else:
                print(f"{child_prefix}{'L-- ' if node.left is not None else 'R-- '}None")
            
            if node.left is not None:
                print_tree(node.left, child_prefix, True)
            else:
                print(f"{child_prefix}L-- None")
    else:
        print(f"{prefix}{'L-- ' if is_left else 'R-- '}None")

def print_tree_simple(node: Optional[AVLNode]):
    """Simple tree printer for debugging rotations"""
    if node is None:
        print("Empty tree")
        return
    
    print(f"Root: {node.key} (height: {node.height}, balance: {_balance_factor(node)})")
    if node.left:
        print(f"  Left: {node.left.key} (h: {node.left.height}, bf: {_balance_factor(node.left)})")
    if node.right:
        print(f"  Right: {node.right.key} (h: {node.right.height}, bf: {_balance_factor(node.right)})")

class AVLTree:
    """AVL Tree implementation for efficient amount-based range queries
    
    Use Case: Find all orders with amounts within ±tolerance of a given amount
    Time Complexity: O(log n + k) where k = number of matching nodes
    """
    def __init__(self):
        self.root: Optional[AVLNode] = None

    def insert(self, key: int, item: Tuple[int, str]):
        """Insert (timestamp, order_id) into the node keyed by amount_cents.
        
        Execution Flow:
        1. Recursively find insertion point (like BST)
        2. If key exists, append to deque (multiple orders same amount)
        3. Update heights and check balance factors on way back up
        4. Apply rotations if tree becomes unbalanced
        5. Return new subtree root
        """
        print(f"\n--- INSERTING key={key}, item={item} ---")
        print("Tree before insertion:")
        print_tree(self.root)
        
        def _ins(node: Optional[AVLNode], key: int, item: Tuple[int, str]) -> AVLNode:
            # Base case: found insertion point
            if node is None:
                print(f"Created new node for key {key}")
                return AVLNode(key, item)
            
            # BST insertion logic
            if key < node.key:
                print(f"Going left from {node.key} (inserting {key})")
                node.left = _ins(node.left, key, item)
            elif key > node.key:
                print(f"Going right from {node.key} (inserting {key})")
                node.right = _ins(node.right, key, item)
            else:
                # Key already exists - append to existing node's deque
                print(f"Appending to existing node {node.key}")
                node.vals.append(item)
                return node
            
            # Update height and check balance (post-order traversal)
            _update(node)
            bf = _balance_factor(node)
            print(f"Node {node.key}: height={node.height}, balance_factor={bf}")
            
            # Four rotation cases for AVL rebalancing:
            # LL (Left-Left): left subtree is heavy and key goes to left-left
            if bf > 1 and key < node.left.key:
                print(f"LL rotation needed at node {node.key}")
                return _rotate_right(node)
            # RR (Right-Right): right subtree is heavy and key goes to right-right
            if bf < -1 and key > node.right.key:
                print(f"RR rotation needed at node {node.key}")
                return _rotate_left(node)
            # LR (Left-Right): left subtree is heavy and key goes to left-right
            if bf > 1 and key > node.left.key:
                print(f"LR rotation needed at node {node.key}")
                node.left = _rotate_left(node.left)
                return _rotate_right(node)
            # RL (Right-Left): right subtree is heavy and key goes to right-left
            if bf < -1 and key < node.right.key:
                print(f"RL rotation needed at node {node.key}")
                node.right = _rotate_right(node.right)
                return _rotate_left(node)
            return node

        self.root = _ins(self.root, key, item)
        print("Tree after insertion:")
        print_tree(self.root)
        print(f"--- END INSERTION for key={key} ---\n")

    def range_query(self, lo: int, hi: int) -> List[AVLNode]:
        """Return nodes whose key is in [lo, hi]. We return nodes (not flattened vals)
        so caller can time-filter values efficiently.
        
        Execution Flow:
        1. In-order traversal with pruning
        2. If node.key > lo: explore left subtree (might have matches)
        3. If lo ≤ node.key ≤ hi: add node to result
        4. If node.key < hi: explore right subtree (might have matches)
        
        This is efficient because we skip entire subtrees that can't contain matches.
        """
        result: List[AVLNode] = []

        def _rq(node: Optional[AVLNode], lo: int, hi: int):
            if not node:
                return
            # Left subtree might contain values in range
            if node.key > lo:
                _rq(node.left, lo, hi)
            # Current node is in range
            if lo <= node.key <= hi:
                result.append(node)
            # Right subtree might contain values in range
            if node.key < hi:
                _rq(node.right, lo, hi)

        _rq(self.root, lo, hi)
        return result

    def prune_older_than(self, cutoff_ts: int) -> int:
        """Lazily prune outdated timestamps from all nodes. Returns total removed.
        For simplicity we don't delete empty nodes here; that keeps code short.
        
        Execution Flow:
        1. Post-order traversal (visit children before parent)
        2. For each node, remove old timestamps from front of deque
        3. Since vals are ordered by insertion time, we can stop when we find recent one
        4. Count total removed items
        
        Memory Management: This prevents unbounded growth as time window slides forward.
        """
        removed = 0

        def _prune(node: Optional[AVLNode]):
            nonlocal removed
            if not node:
                return
            _prune(node.left)      # Process left subtree
            _prune(node.right)     # Process right subtree
            # vals is ordered by insertion time (non-decreasing timestamps)
            # Remove from front while timestamps are too old
            while node.vals and node.vals[0][0] < cutoff_ts:
                node.vals.popleft()
                removed += 1

        _prune(self.root)
        return removed

# -------------------------------
# Fraud detector using AVL Tree + hash indices
# Multi-dimensional fraud detection with sliding time window
# -------------------------------

class FraudDetector:
    """
    Streaming fraud detector with multiple detection strategies:
      1. Amount-based clustering: Similar amounts within tolerance (AVL Tree)
      2. Card + shipping address reuse (Hash index)
      3. Email domain + IP network correlation (Hash index)
      4. Sliding time window to bound memory and focus on recent activity
    
    Execution Flow for each order:
    1. Query AVL tree for similar amounts in time window
    2. Check hash indices for exact matches on suspicious patterns
    3. Apply fraud logic with configurable thresholds
    4. Insert current order into indices for future detection
    5. Periodically prune old data to manage memory
    
    Tune thresholds according to your data and risk appetite.
    """
    def __init__(
        self,
        time_window_sec: int = 24 * 3600,        # 24-hour sliding window
        amount_tolerance_cents: int = 500,        # ±$5 for amount similarity
        threshold_amount_neighbors: int = 5,      # Flag if 5+ similar amounts
        threshold_card_ship: int = 2,             # Flag if same card+postcode used 2+ times
        threshold_email_ip: int = 3,             # Flag if same email+IP used 3+ times
        prune_every: int = 10000                  # Prune every 10k orders
    ):
        # Configuration parameters
        self.tw = time_window_sec
        self.amount_tol = amount_tolerance_cents
        self.th_amt_neighbors = threshold_amount_neighbors
        self.th_card_ship = threshold_card_ship
        self.th_email_ip = threshold_email_ip
        
        # Data structures for fraud detection
        self.amount_index = AVLTree()  # For amount-based range queries
        self.card_ship_index: Dict[Tuple[str, str], Deque[int]] = defaultdict(deque)  # (card_hash, postcode) -> timestamps
        self.email_ip_index: Dict[Tuple[str, str], Deque[int]] = defaultdict(deque)   # (email_domain, ip_prefix) -> timestamps
        
        # Internal state
        self._processed = 0
        self._prune_every = prune_every

    def _prune_deque(self, dq: Deque[int], now_ts: int):
        """Remove timestamps outside time window from deque
        
        Args:
            dq: Deque of timestamps (ordered chronologically)
            now_ts: Current timestamp for window calculation
        
        Since deques are ordered, we efficiently remove from front until all are recent.
        """
        cutoff = now_ts - self.tw
        while dq and dq[0] < cutoff:
            dq.popleft()

    def _add_and_count(self, index: Dict[Any, Deque[int]], key: Any, ts: int) -> int:
        """Add timestamp to index and return count within time window
        
        Execution Flow:
        1. Get deque for this key (creates new deque if key doesn't exist)
        2. Remove old timestamps outside time window
        3. Add current timestamp
        4. Return count of timestamps within window
        
        This combines pruning and counting in one operation for efficiency.
        """
        dq = index[key]
        self._prune_deque(dq, ts)  # Clean up old data first
        dq.append(ts)              # Add current timestamp
        return len(dq)              # Return count within window

    def process_order(self, order: Order) -> Dict[str, Any]:
        """Main fraud detection pipeline - processes one order at a time
        
        Execution Flow:
        1. Amount-based similarity detection using AVL tree range query
        2. Exact pattern matching using hash indices
        3. Apply fraud detection logic with thresholds
        4. Store current order for future comparisons
        5. Periodic memory cleanup
        
        Returns detailed analysis including reasons for suspicion.
        """
        now_ts = order.timestamp
        
        # STEP 1: Amount-based similarity detection
        # Find all orders with amounts within tolerance of current order
        lo = order.amount_cents - self.amount_tol
        hi = order.amount_cents + self.amount_tol
        nodes = self.amount_index.range_query(lo, hi)

        # Filter results to current time window only
        cutoff = now_ts - self.tw
        amount_neighbors = 0
        matched_orders: List[str] = []
        
        for node in nodes:
            # node.vals contains (timestamp, order_id) pairs ordered by insertion time
            # We count only those within our time window
            for ts, oid in node.vals:
                if ts >= cutoff:
                    amount_neighbors += 1
                    matched_orders.append(oid)

        # STEP 2: Exact pattern matching using hash indices
        # These detect specific fraud patterns that are highly suspicious
        card_ship_key = (order.card_hash, order.shipping_postcode)  # Same card to same address
        email_ip_key  = (email_domain(order.email), ip_prefix24(order.ip))  # Same email domain from same network

        # Update indices and get counts within time window
        count_card_ship = self._add_and_count(self.card_ship_index, card_ship_key, now_ts)
        count_email_ip  = self._add_and_count(self.email_ip_index, email_ip_key, now_ts)

        # STEP 3: Apply fraud detection logic
        reasons = []
        if amount_neighbors >= self.th_amt_neighbors:
            reasons.append(f"{amount_neighbors} orders with similar amount in window")
        if count_card_ship >= self.th_card_ship:
            reasons.append(f"{count_card_ship} orders share card+postcode")
        if count_email_ip >= self.th_email_ip:
            reasons.append(f"{count_email_ip} orders share email-domain+IP-prefix")

        is_suspicious = len(reasons) > 0

        # STEP 4: Store current order for future detection
        # This makes current order visible to subsequent orders
        self.amount_index.insert(order.amount_cents, (order.timestamp, order.order_id))
        self._processed += 1

        # STEP 5: Periodic memory cleanup
        # Prune old timestamps from AVL tree to prevent memory bloat
        if self._processed % self._prune_every == 0:
            self.amount_index.prune_older_than(cutoff_ts=cutoff)

        # Return comprehensive analysis
        return {
            "order_id": order.order_id,
            "suspicious": is_suspicious,
            "reasons": reasons,
            "matched_order_ids_by_amount": matched_orders[:50],  # Sample for explainability
            "counts": {
                "amount_neighbors": amount_neighbors,
                "card_ship": count_card_ship,
                "email_ip": count_email_ip
            }
        }

# -------------------------------
# Example usage - demonstrates fraud detection in action
# -------------------------------

if __name__ == "__main__":
    # Initialize fraud detector with custom thresholds
    fd = FraudDetector(
        time_window_sec=6*3600,          # 6-hour sliding window (shorter for demo)
        amount_tolerance_cents=300,      # ±$3 tolerance for amount similarity
        threshold_amount_neighbors=4,    # Flag if 4+ similar amounts in window
        threshold_card_ship=2,           # Flag if same card+postcode used 2+ times
        threshold_email_ip=3,           # Flag if same email+IP used 3+ times
        prune_every=10000               # Prune every 10k orders
    )

    # Create sample orders with various fraud patterns
    base_ts = int(time.time())

    orders = [
        # Normal orders with varying amounts
        Order("o1", base_ts - 100,  10000, "cardA", "a@x.com", "203.0.113.10", "2000"),
        Order("o2", base_ts - 90,   10100, "cardB", "b@x.com", "203.0.113.25", "2000"),
        Order("o3", base_ts - 80,   10050, "cardC", "c@x.com", "203.0.114.9",  "2001"),
        
        # Suspicious: same card (cardA) to same postcode (2000) - potential fraud
        Order("o4", base_ts - 70,   10010, "cardA", "d@x.com", "203.0.113.33", "2000"),
        
        # More orders with similar amounts (around $100)
        Order("o5", base_ts - 60,   9950,  "cardD", "e@x.com", "203.0.115.42", "2002"),
        Order("o6", base_ts - 50,   10005, "cardE", "e@y.com", "203.0.113.77", "2003"),
        
        # Very suspicious: cardA again to same postcode
        Order("o7", base_ts - 40,   10090, "cardA", "f@x.com", "203.0.113.88", "2000"),
        
        # Same email domain (x.com) from similar IP network
        Order("o8", base_ts - 10,   10020, "cardZ", "f@x.com", "203.0.113.99", "2000"),
    ]

    # Process each order and print fraud analysis
    print("Processing orders with fraud detection:\n")
    for o in orders:
        result = fd.process_order(o)
        print(f"Order {result['order_id']}: {'SUSPICIOUS' if result['suspicious'] else 'OK'}")
        if result['suspicious']:
            print(f"  Reasons: {', '.join(result['reasons'])}")
        print(f"  Counts: {result['counts']}")
        print()
