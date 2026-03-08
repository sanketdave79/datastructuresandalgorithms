from dataclasses import dataclass
from collections import deque, defaultdict
from typing import Optional, List, Tuple, Any, Deque, Dict

# -------------------------------
# Simple Order data structure
# -------------------------------

@dataclass
class Order:
    order_id: str
    timestamp: int        # when order was placed
    amount_cents: int     # amount in cents (e.g., $10.50 = 1050)
    card_hash: str        # credit card hash
    email: str            # customer email
    ip: str               # customer IP address
    shipping_postcode: str # delivery postal code

def email_domain(email: str) -> str:
    """Extract domain from email (e.g., 'user@gmail.com' -> 'gmail.com')"""
    try:
        return email.split('@')[1].lower()
    except:
        return ""

def ip_prefix24(ip: str) -> str:
    """Extract /24 network prefix (e.g., '203.0.113.10' -> '203.0.113.0/24')"""
    try:
        octets = ip.split(".")
        return ".".join(octets[:3]) + ".0/24"
    except:
        return "unknown"

# -------------------------------
# AVL Tree Implementation
# -------------------------------

class AVLNode:
    """Node in AVL tree - stores orders grouped by amount"""
    def __init__(self, key: int, item: Tuple[int, str]):
        self.key = key                                    # amount_cents
        self.vals = deque([item])                         # (timestamp, order_id) pairs
        self.left: Optional["AVLNode"] = None
        self.right: Optional["AVLNode"] = None
        self.height = 1                                   # node height for balancing

def height(node: Optional[AVLNode]) -> int:
    """Get node height (0 for None)"""
    return node.height if node else 0

def update_height(node: AVLNode) -> None:
    """Update node height: 1 + max(left_height, right_height)"""
    node.height = 1 + max(height(node.left), height(node.right))

def balance_factor(node: AVLNode) -> int:
    """Calculate balance factor: left_height - right_height"""
    return height(node.left) - height(node.right)

def rotate_right(y: AVLNode) -> AVLNode:
    """Right rotation to fix left-heavy tree"""
    print(f"ROTATE: Right rotation at node {y.key}")
    
    x = y.left
    T2 = x.right if x else None
    
    # Perform rotation
    x.right = y
    y.left = T2
    
    # Update heights
    update_height(y)
    update_height(x)
    
    return x

def rotate_left(x: AVLNode) -> AVLNode:
    """Left rotation to fix right-heavy tree"""
    print(f"ROTATE: Left rotation at node {x.key}")
    
    y = x.right
    T2 = y.left if y else None
    
    # Perform rotation
    y.left = x
    x.right = T2
    
    # Update heights
    update_height(x)
    update_height(y)
    
    return y

def print_tree_simple(node: Optional[AVLNode], level: int = 0) -> None:
    """Simple tree visualization"""
    if node:
        print("  " * level + f"|- {node.key} [h:{node.height}, bf:{balance_factor(node)}] ({len(node.vals)} orders)")
        print_tree_simple(node.right, level + 1)
        print_tree_simple(node.left, level + 1)

class AVLTree:
    """AVL Tree for efficient amount-based range queries"""
    
    def __init__(self):
        self.root: Optional[AVLNode] = None
    
    def insert(self, key: int, item: Tuple[int, str]) -> None:
        """Insert item into tree with automatic balancing"""
        print(f"\nINSERT: Adding amount ${key/100:.2f}")
        print("Tree before:")
        print_tree_simple(self.root)
        
        def insert_recursive(node: Optional[AVLNode], key: int, item: Tuple[int, str]) -> AVLNode:
            # Base case: create new node
            if node is None:
                return AVLNode(key, item)
            
            # BST insertion
            if key < node.key:
                node.left = insert_recursive(node.left, key, item)
            elif key > node.key:
                node.right = insert_recursive(node.right, key, item)
            else:
                # Key exists - append to existing node
                node.vals.append(item)
                return node
            
            # Update height and check balance
            update_height(node)
            bf = balance_factor(node)
            
            print(f"Node {node.key}: height={node.height}, balance={bf}")
            
            # Four rotation cases
            # Left-Left (LL)
            if bf > 1 and key < node.left.key:
                print("BALANCE: LL case - need right rotation")
                return rotate_right(node)
            
            # Right-Right (RR)
            if bf < -1 and key > node.right.key:
                print("BALANCE: RR case - need left rotation")
                return rotate_left(node)
            
            # Left-Right (LR)
            if bf > 1 and key > node.left.key:
                print("BALANCE: LR case - need left-right rotation")
                node.left = rotate_left(node.left)
                return rotate_right(node)
            
            # Right-Left (RL)
            if bf < -1 and key < node.right.key:
                print("BALANCE: RL case - need right-left rotation")
                node.right = rotate_right(node.right)
                return rotate_left(node)
            
            return node
        
        self.root = insert_recursive(self.root, key, item)
        
        print("Tree after:")
        print_tree_simple(self.root)
        print("INSERT: Complete\n")
    
    def range_query(self, lo: int, hi: int) -> List[AVLNode]:
        """Find all nodes with keys in range [lo, hi]"""
        result = []
        
        def query_recursive(node: Optional[AVLNode], lo: int, hi: int):
            if not node:
                return
            
            # If current node key > lo, search left subtree
            if node.key > lo:
                query_recursive(node.left, lo, hi)
            
            # If current node is in range, add to result
            if lo <= node.key <= hi:
                result.append(node)
            
            # If current node key < hi, search right subtree
            if node.key < hi:
                query_recursive(node.right, lo, hi)
        
        query_recursive(self.root, lo, hi)
        return result

# -------------------------------
# Simple Fraud Detector
# -------------------------------

class SimpleFraudDetector:
    """Basic fraud detection using AVL tree + hash indices"""
    
    def __init__(self):
        # Detection parameters
        self.time_window = 6 * 3600  # 6 hours
        self.amount_tolerance = 300   # ±$3
        self.threshold_neighbors = 4  # flag if 4+ similar amounts
        self.threshold_card_ship = 2  # flag if same card+postcode 2+ times
        self.threshold_email_ip = 3   # flag if same email+IP 3+ times
        
        # Data structures
        self.amount_index = AVLTree()  # AVL tree for amount ranges
        self.card_ship_index: Dict[Tuple[str, str], Deque[int]] = defaultdict(deque)
        self.email_ip_index: Dict[Tuple[str, str], Deque[int]] = defaultdict(deque)
    
    def prune_old_timestamps(self, dq: Deque[int], current_time: int) -> None:
        """Remove timestamps outside time window"""
        cutoff = current_time - self.time_window
        while dq and dq[0] < cutoff:
            dq.popleft()
    
    def add_to_index(self, index: Dict[Any, Deque[int]], key: Any, timestamp: int) -> int:
        """Add timestamp to index and return count within window"""
        dq = index[key]
        self.prune_old_timestamps(dq, timestamp)
        dq.append(timestamp)
        return len(dq)
    
    def process_order(self, order: Order) -> dict:
        """Process single order and detect fraud"""
        print(f"\nPROCESSING: Order {order.order_id} (${order.amount_cents/100:.2f})")
        
        # Step 1: Find similar amounts using AVL tree
        lo = order.amount_cents - self.amount_tolerance
        hi = order.amount_cents + self.amount_tolerance
        similar_nodes = self.amount_index.range_query(lo, hi)
        
        # Count recent similar orders
        cutoff = order.timestamp - self.time_window
        similar_count = 0
        for node in similar_nodes:
            for ts, _ in node.vals:
                if ts >= cutoff:
                    similar_count += 1
        
        # Step 2: Check exact patterns
        card_ship_key = (order.card_hash, order.shipping_postcode)
        email_ip_key = (email_domain(order.email), ip_prefix24(order.ip))
        
        card_ship_count = self.add_to_index(self.card_ship_index, card_ship_key, order.timestamp)
        email_ip_count = self.add_to_index(self.email_ip_index, email_ip_key, order.timestamp)
        
        # Step 3: Apply fraud rules
        reasons = []
        if similar_count >= self.threshold_neighbors:
            reasons.append(f"{similar_count} orders with similar amount")
        if card_ship_count >= self.threshold_card_ship:
            reasons.append(f"{card_ship_count} orders share card+postcode")
        if email_ip_count >= self.threshold_email_ip:
            reasons.append(f"{email_ip_count} orders share email+IP")
        
        is_suspicious = len(reasons) > 0
        
        # Step 4: Store current order for future detection
        self.amount_index.insert(order.amount_cents, (order.timestamp, order.order_id))
        
        # Return results
        result = {
            "order_id": order.order_id,
            "suspicious": is_suspicious,
            "reasons": reasons,
            "counts": {
                "similar_amounts": similar_count,
                "card_ship": card_ship_count,
                "email_ip": email_ip_count
            }
        }
        
        status = "SUSPICIOUS" if is_suspicious else "OK"
        print(f"RESULT: {status} - {order.order_id}")
        if reasons:
            print(f"   Reasons: {', '.join(reasons)}")
        print(f"   Counts: {result['counts']}")
        
        return result

# -------------------------------
# Example Usage
# -------------------------------

if __name__ == "__main__":
    print("Starting Simple Fraud Detection Demo\n")
    
    # Create detector
    detector = SimpleFraudDetector()
    
    # Sample orders with various patterns
    base_time = 1000000  # simplified timestamp
    
    orders = [
        Order("o1", base_time, 10000, "cardA", "alice@gmail.com", "203.0.113.10", "2000"),
        Order("o2", base_time + 10, 10100, "cardB", "bob@gmail.com", "203.0.113.20", "2000"),
        Order("o3", base_time + 20, 10050, "cardC", "charlie@gmail.com", "203.0.113.30", "2001"),
        Order("o4", base_time + 30, 10010, "cardA", "dave@gmail.com", "203.0.113.40", "2000"),  # Same card+postcode
        Order("o5", base_time + 40, 9950, "cardD", "eve@gmail.com", "203.0.113.50", "2002"),
        Order("o6", base_time + 50, 10005, "cardE", "frank@gmail.com", "203.0.113.60", "2003"),
        Order("o7", base_time + 60, 10090, "cardA", "grace@gmail.com", "203.0.113.70", "2000"),  # Same card+postcode again
        Order("o8", base_time + 70, 10020, "cardF", "hank@gmail.com", "203.0.113.80", "2000"),  # Same email domain+IP
    ]
    
    # Process all orders
    for order in orders:
        detector.process_order(order)
    
    print("\nDemo Complete!")
