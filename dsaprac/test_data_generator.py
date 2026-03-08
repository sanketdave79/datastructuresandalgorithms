#!/usr/bin/env python3
"""
Test Data Generator for DSA Questions
Creates comprehensive test data for all functions in takeofftakeoff.py and question2_avltree.py
"""

import random
import time
import string
from dataclasses import dataclass
from typing import List, Dict, Any, Tuple
import ipaddress

# -------------------------------
# Test Data Classes
# -------------------------------

@dataclass
class Customer:
    id: int
    name: str
    email: str
    
@dataclass 
class Order:
    customer_id: int
    card: str
    postcode: str
    amount: float
    
@dataclass
class LogEntry:
    timestamp: int
    level: str
    message: str

@dataclass
class Song:
    title: str
    artist: str
    duration: int

@dataclass
class Movie:
    title: str
    year: int
    rating: float
    genre: str

@dataclass
class TradeOrder:
    price: float
    quantity: int
    symbol: str

# -------------------------------
# Data Generator Functions
# -------------------------------

def generate_customers(n: int = 100) -> List[Customer]:
    """Generate test customer data"""
    customers = []
    for i in range(n):
        customers.append(Customer(
            id=i,
            name=f"Customer_{i}",
            email=f"user{i}@example.com"
        ))
    return customers

def generate_orders(customers: List[Customer], n: int = 500) -> List[Order]:
    """Generate test order data"""
    orders = []
    postcodes = [f"{1000 + i:04d}" for i in range(50)]
    cards = [f"card_{i:04d}" for i in range(20)]
    
    for i in range(n):
        orders.append(Order(
            customer_id=random.choice(customers).id,
            card=random.choice(cards),
            postcode=random.choice(postcodes),
            amount=round(random.uniform(10.0, 500.0), 2)
        ))
    return orders

def generate_log_entries(n: int = 1000) -> List[LogEntry]:
    """Generate test log data"""
    levels = ["INFO", "WARNING", "ERROR", "DEBUG"]
    messages = [
        "User login successful",
        "Database connection established", 
        "File processed",
        "Cache miss",
        "API call completed",
        "Validation failed",
        "Payment processed"
    ]
    
    entries = []
    base_time = int(time.time()) - 3600  # 1 hour ago
    
    for i in range(n):
        entries.append(LogEntry(
            timestamp=base_time + i * random.randint(1, 10),
            level=random.choice(levels),
            message=random.choice(messages)
        ))
    return entries

def generate_songs(n: int = 200) -> List[Song]:
    """Generate test music data"""
    artists = ["Artist_A", "Artist_B", "Artist_C", "Artist_D", "Artist_E"]
    songs = []
    
    for i in range(n):
        songs.append(Song(
            title=f"Song_{i}",
            artist=random.choice(artists),
            duration=random.randint(120, 300)  # 2-5 minutes
        ))
    return songs

def generate_movies(n: int = 150) -> List[Movie]:
    """Generate test movie data"""
    genres = ["Action", "Comedy", "Drama", "Horror", "Sci-Fi", "Romance"]
    movies = []
    
    for i in range(n):
        movies.append(Movie(
            title=f"Movie_{i}",
            year=random.randint(1980, 2024),
            rating=round(random.uniform(1.0, 10.0), 1),
            genre=random.choice(genres)
        ))
    return movies

def generate_trade_orders(n: int = 1000) -> List[TradeOrder]:
    """Generate test trading data"""
    symbols = ["AAPL", "GOOGL", "MSFT", "AMZN", "TSLA"]
    orders = []
    
    for i in range(n):
        orders.append(TradeOrder(
            price=round(random.uniform(50.0, 500.0), 2),
            quantity=random.randint(1, 1000),
            symbol=random.choice(symbols)
        ))
    return orders

def generate_words_for_autocomplete(n: int = 1000) -> List[str]:
    """Generate words for autocomplete testing"""
    words = []
    prefixes = ["apple", "banana", "cherry", "date", "elderberry", "fig", "grape"]
    
    for i in range(n):
        prefix = random.choice(prefixes)
        suffix = ''.join(random.choices(string.ascii_lowercase, k=random.randint(3, 8)))
        words.append(prefix + suffix)
    
    # Add some common words
    words.extend(["application", "appetite", "apparatus", "banana", "bandana", "cherry", "cherish"])
    return list(set(words))  # Remove duplicates

def generate_coordinates(n: int = 500) -> List[Tuple[float, float]]:
    """Generate geographic coordinates for spatial indexing"""
    coords = []
    for i in range(n):
        x = random.uniform(0, 1000)
        y = random.uniform(0, 1000)
        coords.append((x, y))
    return coords

def generate_file_system_structure() -> Dict[str, Any]:
    """Generate nested file system structure for folder size calculation"""
    def create_folder(name: str, depth: int, max_depth: int) -> Dict[str, Any]:
        if depth >= max_depth:
            return random.randint(100, 10000)  # File size in bytes
        
        folder = {}
        num_items = random.randint(2, 5)
        for i in range(num_items):
            item_name = f"{name}_item_{i}"
            if random.random() < 0.7:  # 70% chance of folder
                folder[item_name] = create_folder(item_name, depth + 1, max_depth)
            else:
                folder[item_name] = random.randint(50, 5000)  # File size
        
        return folder
    
    return create_folder("root", 0, 3)

def generate_sudoku_board() -> List[List[int]]:
    """Generate a partially filled Sudoku board"""
    board = [[0 for _ in range(9)] for _ in range(9)]
    
    # Fill some cells with valid numbers
    for _ in range(30):  # Fill 30 cells
        row = random.randint(0, 8)
        col = random.randint(0, 8)
        num = random.randint(1, 9)
        
        # Simple validation (not perfect, but good for testing)
        valid = True
        for i in range(9):
            if board[row][i] == num or board[i][col] == num:
                valid = False
                break
        
        if valid:
            box_row, box_col = 3 * (row // 3), 3 * (col // 3)
            for i in range(box_row, box_row + 3):
                for j in range(box_col, box_col + 3):
                    if board[i][j] == num:
                        valid = False
                        break
                if not valid:
                    break
        
        if valid:
            board[row][col] = num
    
    return board

def generate_graph_data() -> Dict[str, Any]:
    """Generate graph data for shortest path and MST algorithms"""
    nodes = [f"Node_{i}" for i in range(10)]
    edges = []
    
    # Create a connected graph
    for i in range(len(nodes)):
        for j in range(i + 1, len(nodes)):
            if random.random() < 0.3:  # 30% chance of edge
                weight = random.randint(1, 20)
                edges.append((nodes[i], nodes[j], weight))
    
    # Ensure connectivity by adding some guaranteed edges
    for i in range(len(nodes) - 1):
        weight = random.randint(1, 10)
        edges.append((nodes[i], nodes[i + 1], weight))
    
    return {"nodes": nodes, "edges": edges}

def generate_social_network_data() -> Dict[str, List[str]]:
    """Generate social network friendships"""
    users = [f"User_{i}" for i in range(20)]
    friendships = {}
    
    for user in users:
        friendships[user] = []
    
    # Create random friendships
    for _ in range(50):
        user1, user2 = random.sample(users, 2)
        if user2 not in friendships[user1]:
            friendships[user1].append(user2)
            friendships[user2].append(user1)
    
    return friendships

# -------------------------------
# Specialized Data for question2_avltree.py
# -------------------------------

def generate_fraud_detection_orders(n: int = 100) -> List['Order']:
    """Generate orders specifically for fraud detection testing"""
    from question2_avltree import Order
    
    base_ts = int(time.time())
    orders = []
    
    # Normal orders
    for i in range(n // 2):
        orders.append(Order(
            order_id=f"normal_{i}",
            timestamp=base_ts - random.randint(0, 3600),
            amount_cents=random.randint(1000, 50000),
            card_hash=f"card_{random.randint(0, 20)}",
            email=f"user{i}@example.com",
            ip=f"192.168.{random.randint(1, 255)}.{random.randint(1, 255)}",
            shipping_postcode=f"{10000 + random.randint(0, 999)}"
        ))
    
    # Suspicious orders (same patterns)
    suspicious_card = "suspicious_card_001"
    suspicious_postcode = "12345"
    suspicious_email_domain = "suspicious.com"
    suspicious_ip_prefix = "203.0.113"
    
    for i in range(n // 2):
        orders.append(Order(
            order_id=f"suspicious_{i}",
            timestamp=base_ts - random.randint(0, 3600),
            amount_cents=10000 + random.randint(-500, 500),  # Similar amounts
            card_hash=suspicious_card if random.random() < 0.7 else f"card_{random.randint(0, 20)}",
            email=f"fraudster{i}@{suspicious_email_domain}" if random.random() < 0.6 else f"user{i}@example.com",
            ip=f"{suspicious_ip_prefix}.{random.randint(1, 255)}" if random.random() < 0.6 else f"192.168.{random.randint(1, 255)}.{random.randint(1, 255)}",
            shipping_postcode=suspicious_postcode if random.random() < 0.8 else f"{10000 + random.randint(0, 999)}"
        ))
    
    return orders

# -------------------------------
# Main Data Generation Function
# -------------------------------

def generate_all_test_data() -> Dict[str, Any]:
    """Generate all test data for DSA questions"""
    return {
        "customers": generate_customers(50),
        "orders": generate_orders(generate_customers(50), 200),
        "log_entries": generate_log_entries(500),
        "songs": generate_songs(100),
        "movies": generate_movies(75),
        "trade_orders": generate_trade_orders(500),
        "autocomplete_words": generate_words_for_autocomplete(500),
        "coordinates": generate_coordinates(250),
        "file_system": generate_file_system_structure(),
        "sudoku_board": generate_sudoku_board(),
        "graph_data": generate_graph_data(),
        "social_network": generate_social_network_data(),
        "fraud_orders": generate_fraud_detection_orders(50)
    }

if __name__ == "__main__":
    # Generate and save test data
    test_data = generate_all_test_data()
    
    print("Generated test data:")
    for key, value in test_data.items():
        if isinstance(value, list):
            print(f"  {key}: {len(value)} items")
        else:
            print(f"  {key}: Generated")
    
    # Save to file for later use
    import pickle
    with open("test_data.pkl", "wb") as f:
        pickle.dump(test_data, f)
    print("\nTest data saved to 'test_data.pkl'")
