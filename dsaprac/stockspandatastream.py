class StockSpanner:
    # Stack-based solution to calculate stock span - consecutive days where price <= current price
    # Optimized O(n) time complexity using (price, span) pairs

    def __init__(self):
        # Initialize empty stack to store (price, span) tuples
        self.stack = []

    def next(self, price: int) -> int:
        # Initialize span to 1 (current day always counts)
        span = 1
        
        # Find elements to remove using for loop (still O(n) overall)
        elements_to_remove = []
        for i in range(len(self.stack) - 1, -1, -1):
            if self.stack[i][0] <= price:
                elements_to_remove.append(self.stack[i])
            else:
                break
        
        # Accumulate spans from elements to be removed
        for prev_price, prev_span in elements_to_remove:
            span += prev_span
        
        # Remove those elements from stack (they are at the end)
        if elements_to_remove:
            self.stack = self.stack[:-len(elements_to_remove)]
        
        # Push current price and its calculated span onto stack
        self.stack.append((price, span))
        
        return span


# Your StockSpanner object will be instantiated and called as such:
# obj = StockSpanner()
# param_1 = obj.next(price)

# Example 1
# Input
# ["StockSpanner", "next", "next", "next", "next", "next", "next", "next"]
# [[], [100], [80], [60], [70], [60], [75], [85]]
# Output
# [null, 1, 1, 1, 2, 1, 4, 6]

# Explanation
# StockSpanner stockSpanner = new StockSpanner();
# stockSpanner.next(100); // return 1
# stockSpanner.next(80);  // return 1
# stockSpanner.next(60);  // return 1
# stockSpanner.next(70);  // return 2
# stockSpanner.next(60);  // return 1
# stockSpanner.next(75);  // return 4, because the last 4 prices (including today's price of 75) were less than or equal to today's price.
# stockSpanner.next(85);  // return 6


# Design an algorithm that collects daily price quotes for some stock and returns the span of that stock's price for the current day.

# The span of the stock's price in one day is the maximum number of consecutive days (starting from that day and going backward) for which the stock price was less than or equal to the price of that day.

# For example, if the prices of the stock in the last four days is [7,2,1,2] and the price of the stock today is 2, then the span of today is 4 because starting from today, the price of the stock was less than or equal 2 for 4 consecutive days.
# Also, if the prices of the stock in the last four days is [7,34,1,2] and the price of the stock today is 8, then the span of today is 3 because starting from today, the price of the stock was less than or equal 8 for 3 consecutive days.
# Implement the StockSpanner class:

# StockSpanner() Initializes the object of the class.
# int next(int price) Returns the span of the stock's price given that today's price is price.


def test_stock_spanner():
    """
    Test case based on the provided example:
    Input: ["StockSpanner", "next", "next", "next", "next", "next", "next", "next"]
    [[], [100], [80], [60], [70], [60], [75], [85]]
    Output: [null, 1, 1, 1, 2, 1, 4, 6]
    """
    spanner = StockSpanner()
    
    # Test the sequence of prices from the example
    prices = [100, 80, 60, 70, 60, 75, 85]
    expected_spans = [1, 1, 1, 2, 1, 4, 6]
    actual_spans = []
    
    for i, price in enumerate(prices):
        span = spanner.next(price)
        actual_spans.append(span)
        expected = expected_spans[i]
        assert span == expected, f"Day {i+1}: price={price}, expected span={expected}, got {span}"
        print(f"Day {i+1}: price={price}, span={span} ")
    
    print(f"\nAll test cases passed!")
    print(f"Input prices: {prices}")
    print(f"Expected spans: {expected_spans}")
    print(f"Actual spans: {actual_spans}")
    print(f"Test passed: {actual_spans == expected_spans}")
    
    # Additional test cases
    print("\n--- Additional Test Cases ---")
    
    # Test case 2: All increasing prices
    spanner2 = StockSpanner()
    increasing_prices = [10, 20, 30, 40, 50]
    expected_increasing = [1, 2, 3, 4, 5]
    actual_increasing = [spanner2.next(p) for p in increasing_prices]
    assert actual_increasing == expected_increasing, f"Increasing test failed: {actual_increasing} != {expected_increasing}"
    print(f"Increasing prices test passed: {actual_increasing}")
    
    # Test case 3: All decreasing prices
    spanner3 = StockSpanner()
    decreasing_prices = [50, 40, 30, 20, 10]
    expected_decreasing = [1, 1, 1, 1, 1]
    actual_decreasing = [spanner3.next(p) for p in decreasing_prices]
    assert actual_decreasing == expected_decreasing, f"Decreasing test failed: {actual_decreasing} != {expected_decreasing}"
    print(f"Decreasing prices test passed: {actual_decreasing}")
    
    # Test case 4: Mixed pattern
    spanner4 = StockSpanner()
    mixed_prices = [7, 2, 1, 2, 3, 4, 5]
    expected_mixed = [1, 1, 1, 3, 4, 5, 6]
    actual_mixed = [spanner4.next(p) for p in mixed_prices]
    assert actual_mixed == expected_mixed, f"Mixed pattern test failed: {actual_mixed} != {expected_mixed}"
    print(f"Mixed pattern test passed: {actual_mixed}")
    
    print("\nAll additional test cases passed!")


# Run the test case
if __name__ == "__main__":
    test_stock_spanner()






