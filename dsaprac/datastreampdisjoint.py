from typing import List

class SummaryRanges:
    def __init__(self):
        # Use set to store unique numbers and handle duplicates automatically
        self.nums = set()
        
    def addNum(self, value: int) -> None:
        # Add number to set - O(1) time complexity
        # Set automatically handles duplicate values
        self.nums.add(value)
        
    def getIntervals(self) -> List[List[int]]:
        # Handle empty case - no numbers added yet
        if not self.nums:
            return []
            
        # Convert set to sorted list to process numbers in order
        # This is the bottleneck: O(n log n) time complexity
        sorted_nums = sorted(self.nums)
        
        # Initialize result list to store disjoint intervals
        intervals = []
        
        # Start first interval with the smallest number
        start = sorted_nums[0]
        end = sorted_nums[0]
        
        # Iterate through remaining numbers to find consecutive sequences
        for i in range(1, len(sorted_nums)):
            current_num = sorted_nums[i]
            
            # Check if current number continues the current interval
            # Consecutive means exactly 1 greater than end
            if current_num == end + 1:
                # Extend the current interval
                end = current_num
            else:
                # Gap found - current number doesn't belong to current interval
                # Save the completed interval and start a new one
                intervals.append([start, end])
                start = end = current_num
                
        # Don't forget to add the last interval after loop ends
        intervals.append([start, end])
        
        return intervals
        
# Given a data stream input of non-negative integers a1, a2, ..., an, summarize the numbers seen so far as a list of disjoint intervals.

# Implement the SummaryRanges class:

# SummaryRanges() Initializes the object with an empty stream.
# void addNum(int value) Adds the integer value to the stream.
# int[][] getIntervals() Returns a summary of the integers in the stream currently as a list of disjoint intervals [starti, endi]. The answer should be sorted by starti.

# input

# ["SummaryRanges","addNum","getIntervals","addNum","getIntervals","addNum","getIntervals","addNum","getIntervals","addNum","getIntervals"]

# [[],[1],[],[3],[],[7],[],[2],[],[6],[]]

# ouput

# [null,null,[[1,1]],null,[[1,1],[3,3]],null,[[1,1],[3,3],[7,7]],null,[[1,3],[7,7]],null,[[1,3],[6,7]]]


# Your SummaryRanges object will be instantiated and called as such:
# obj = SummaryRanges()
# obj.addNum(value)
# param_2 = obj.getIntervals()