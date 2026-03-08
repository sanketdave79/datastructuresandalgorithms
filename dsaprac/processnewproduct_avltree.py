from dataclasses import dataclass
from collections import deque, defaultdict
from typing import Optional, List, Tuple, Any, Deque, Dict

@dataclass
class Product:
    timestamp: int
    product_id: str
    category: int
    price_cents: int
    description: str
    actual_rating: float
    initial_rating: float
    visit_count: int
    last_visitsale_timestamp: int

class AvlNode:
    def __init__(self, key: int, item: Tuple[int, str]):
        self.key = key                                    # actual_rating
        self.vals = deque([item])                         # (timestamp, product_id) pairs
        self.left: Optional["AVLNode"] = None
        self.right: Optional["AVLNode"] = None
        self.height = 1                                   # node height for balancing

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

class NewProductProcessor:
    def __init__(self):
        # detection parameter
        self.time_window = 6 * 3600  # 6 hours
        self.threshold_rating = 1
        self.threshold_neighbors = 7
        self.category = defaultdict(deque)
        # data structure
        self.rating_index = AVLTree()
    
    def prune_new_timestamps(self, dq: Deque[int], current_time: int) -> None:
        """Remove timestamps within time window"""
        # Remove products that are within 6 hours (recent)
        cutoff = current_time - self.time_window
        while dq and dq[0] >= cutoff:
            dq.popleft()
    
    def add_to_index(self, index: Dict[Any, Deque[int]], key: Any, timestamp: int) -> int:
        """Add timestamp to index and return count within window"""
        dq = index[key]
        self.prune_new_timestamps(dq, timestamp)
        dq.append(timestamp)
        return len(dq)
    
    def process_product(self, product: Product) -> dict:

        # find old similar underperforming products and check if product is out of trend
        lo = product.actual_rating - self.threshold_rating
        hi = product.actual_rating
        similar_nodes = self.rating_index.range_query(lo, hi)
        
        # count recent similar products within time window and out of time window
        similar_within_window = 0
        similar_out_window = 0
        cutoff = product.last_visitsale_timestamp - self.time_window
        for node in similar_nodes:
            for ts, _, cat in node.vals:
                if ts >= cutoff:
                    similar_within_window += 1
                else:
                    similar_out_window += 1
        
        # Apply rule for when product is considered out of trend

        reasons = []
        
        # if all the products have last visit sale timestamp outside time window and the new product category is similar to one of the old products then the new product is out of trend
        all_categories = [cat for node in similar_nodes for _, _, cat in node.vals]
        category_match = product.category in all_categories
        print("/" * 30)
        print(f"Product category: {product.category}")
        print(f"Similar categories: {all_categories}")
        print(f"Category match: {category_match}")
        print(f"Out window: {similar_out_window}, In window: {similar_within_window}")
        print("/" * 30)
        if similar_out_window > similar_within_window and category_match:
            reasons.append("This product is falling in category of not trending products")
        
        is_out_of_trend = len(reasons) > 0

        # store current product
        self.rating_index.insert(product.actual_rating, (product.last_visitsale_timestamp, product.product_id, product.category))

        # Return results
        result = {
            "product_id": product.product_id,
            "Trend Information": is_out_of_trend,
            "reasons": reasons,
            "counts": {
                "similar_out_of_window": similar_out_window,
                "similar_in_window": similar_within_window,
            }
        }

        status = "OUT OF TREND" if is_out_of_trend else "OK"
        print(f"RESULT: {status} - {product.product_id}")
        if reasons:
            print(f"   Reasons: {', '.join(reasons)}")
        print(f"   Counts: {result['counts']}")
        
        return result
        
if __name__ == "__main__":
    print("Starting Trend Detection Demo\n")
    
    # Create detector
    detector = NewProductProcessor()
    
    # Sample products with various patterns
    base_time = 1000000  # simplified timestamp
    
    products = [
        # Products outside 6-hour window (older) - low ratings
        Product(base_time - 7*3600, "p1", 10000, 1, 1, 1.5, 4.0, 5, base_time - 7*3600),
        Product(base_time - 8*3600, "p2", 15000, 2, 2, 1.0, 4.5, 3, base_time - 8*3600),
        Product(base_time - 9*3600, "p3", 20000, 1, 1, 1.8, 4.2, 2, base_time - 9*3600),
        Product(base_time - 10*3600, "p4", 12000, 1, 1, 1.2, 3.8, 4, base_time - 10*3600),
        
        # Products within 6-hour window (recent) - high ratings
        Product(base_time, "p5", 18000, 8, 2, 3.5, 4.0, 6, base_time),
        Product(base_time + 3600, "p6", 25000, 8, 3, 4.0, 4.5, 8, base_time + 3600),
        Product(base_time + 7200, "p7", 30000, 8, 1, 3.8, 4.2, 7, base_time + 7200),
        Product(base_time + 10800, "p8", 22000, 8, 2, 3.2, 3.9, 5, base_time + 10800),
        
        # Test products that should trigger OUT OF TREND
        # New product with low rating similar to old products, same category as old products
        Product(base_time + 14400, "p9", 16000, 1, 1, 1.6, 4.1, 3, base_time + 14400),  # Should be OUT OF TREND
        Product(base_time + 18000, "p10", 16000, 2, 2, 1.3, 4.3, 4, base_time + 18000), # Should be OUT OF TREND
        
        # Test products that should be OK
        # New product with low rating but different category
        Product(base_time + 21600, "p11", 16000, 9, 9, 1.4, 4.0, 2, base_time + 21600), # Should be OK
        # New product with high rating
        Product(base_time + 25200, "p12", 19000, 1, 1, 3.6, 4.1, 5, base_time + 25200), # Should be OK
    ]
    
    # Process all products
    for product in products:
        detector.process_product(product)
    
    print("\nDemo Complete!")
        
