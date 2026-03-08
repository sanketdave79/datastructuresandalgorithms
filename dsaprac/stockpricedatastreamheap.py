import heapq
class StockPrice(object):

    def __init__(self):
        self.time_price = {}        
        self.max_heap = []          
        self.min_heap = []          
        self.latest_time = 0

    def update(self, timestamp, price):
        """
        :type timestamp: int
        :type price: int
        :rtype: None
        """
        self.time_price[timestamp] = price
        self.latest_time = max(self.latest_time, timestamp)

        heapq.heappush(self.max_heap, (-price, timestamp))
        heapq.heappush(self.min_heap, (price, timestamp))

    def current(self):
        """
        :rtype: int
        """
        return self.time_price[self.latest_time]

    def maximum(self):
        """
        :rtype: int
        """
        while True:
            price, timestamp = self.max_heap[0]
            if self.time_price[timestamp] == -price:
                return -price
            heapq.heappop(self.max_heap)

    def minimum(self):
        """
        :rtype: int
        """
        while True:
            price, timestamp = self.min_heap[0]
            if self.time_price[timestamp] == price:
                return price
            heapq.heappop(self.min_heap)


# Your StockPrice object will be instantiated and called as such:
# obj = StockPrice()
# obj.update(timestamp,price)
# param_2 = obj.current()
# param_3 = obj.maximum()
# param_4 = obj.minimum()
        


# Your StockPrice object will be instantiated and called as such:
# obj = StockPrice()
# obj.update(timestamp,price)
# param_2 = obj.current()
# param_3 = obj.maximum()
# param_4 = obj.minimum()

# Your StockPrice object will be instantiated and called as such:
# obj = StockPrice()
# obj.update(timestamp,price)
# param_2 = obj.current()
# param_3 = obj.maximum()
# param_4 = obj.minimum()

# Input
# ["StockPrice", "update", "update", "current", "maximum", "update", "maximum", "update", "minimum"]
# [[], [1, 10], [2, 5], [], [], [1, 3], [], [4, 2], []]
# Output
# [null, null, null, 5, 10, null, 5, null, 2]

# Explanation
# StockPrice stockPrice = new StockPrice();
# stockPrice.update(1, 10); // Timestamps are [1] with corresponding prices [10].
# stockPrice.update(2, 5);  // Timestamps are [1,2] with corresponding prices [10,5].
# stockPrice.current();     // return 5, the latest timestamp is 2 with the price being 5.
# stockPrice.maximum();     // return 10, the maximum price is 10 at timestamp 1.
# stockPrice.update(1, 3);  // The previous timestamp 1 had the wrong price, so it is updated to 3.
#                           // Timestamps are [1,2] with corresponding prices [3,5].
# stockPrice.maximum();     // return 5, the maximum price is 5 after the correction.
# stockPrice.update(4, 2);  // Timestamps are [1,2,4] with corresponding prices [3,5,2].
# stockPrice.minimum();     // return 2, the minimum price is 2 at timestamp 4.


# You are given a stream of records about a particular stock. Each record contains a timestamp and the corresponding price of the stock at that timestamp.

# Unfortunately due to the volatile nature of the stock market, the records do not come in order. Even worse, some records may be incorrect. Another record with the same timestamp may appear later in the stream correcting the price of the previous wrong record.

# Implement the StockPrice class:
# StockPrice() Initializes the object with no price records.
# void update(int timestamp, int price) Updates the price of the stock at the given timestamp.
# int current() Returns the latest price of the stock.
# int maximum() Returns the maximum price of the stock.
# int minimum() Returns the minimum price of the stock.


def test_stock_price():
    """
    Test case based on the provided example:
    Input: ["StockPrice", "update", "update", "current", "maximum", "update", "maximum", "update", "minimum"]
    [[], [1, 10], [2, 5], [], [], [1, 3], [], [4, 2], []]
    Output: [null, null, null, 5, 10, null, 5, null, 2]
    """
    stock = StockPrice()
    
    # Initial updates
    stock.update(1, 10)  # Timestamps: [1] with prices [10]
    stock.update(2, 5)   # Timestamps: [1,2] with prices [10,5]
    
    # Test current and maximum
    assert stock.current() == 5, f"Expected current=5, got {stock.current()}"
    assert stock.maximum() == 10, f"Expected maximum=10, got {stock.maximum()}"
    
    # Update timestamp 1 with new price (correction)
    stock.update(1, 3)   # Timestamps: [1,2] with prices [3,5]
    
    # Test maximum after correction
    assert stock.maximum() == 5, f"Expected maximum=5 after correction, got {stock.maximum()}"
    
    # Add new timestamp
    stock.update(4, 2)   # Timestamps: [1,2,4] with prices [3,5,2]
    
    # Test minimum
    assert stock.minimum() == 2, f"Expected minimum=2, got {stock.minimum()}"
    
    print("All test cases passed!")
    print(f"Final state: current={stock.current()}, maximum={stock.maximum()}, minimum={stock.minimum()}")

# Run the test case
if __name__ == "__main__":
    test_stock_price()