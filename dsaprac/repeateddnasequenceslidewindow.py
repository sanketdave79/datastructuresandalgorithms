# The DNA sequence is composed of a series of nucleotides abbreviated as 'A', 'C', 'G', and 'T'.

# For example, "ACGAATTCCG" is a DNA sequence.
# When studying DNA, it's useful to identify repeated sequences within the DNA.

# Given a string s that represents a DNA sequence, return all the 10-letter-long sequences (substrings) 
# that occur more than once in a DNA molecule. You may return the answer in any order.

from typing import List

class Solution:
    def findRepeatedDnaSequences(self, dna_sequence: str) -> List[str]:
        """
        Find all 10-letter DNA sequences that appear more than once.
        
        Uses a sliding window approach with hash map for O(n) time complexity.
        """
        SEQUENCE_LENGTH = 10  # Fixed length for DNA sequences to check
        repeated_sequences = []  # List to store sequences that appear more than once
        sequence_count = {}     # Dictionary to count occurrences of each sequence
        
        # Iterate through each possible starting position for a 10-character window
        # Start from 0 and go until we can still fit a full 10-character sequence
        for window_start in range(len(dna_sequence) - SEQUENCE_LENGTH + 1):
            # Extract current 10-character DNA sequence
            current_sequence = dna_sequence[window_start:window_start + SEQUENCE_LENGTH]
            
            # Count occurrences of this sequence
            if current_sequence not in sequence_count:
                sequence_count[current_sequence] = 1
            else:
                # If this is the second occurrence, add to results
                if sequence_count[current_sequence] == 1:
                    repeated_sequences.append(current_sequence)  
                sequence_count[current_sequence] += 1
        
        return repeated_sequences



def sliding_window_example(nums, window_size):
    """
    Simple sliding window example that finds the maximum sum in any window
    """
    # Handle edge case where window is larger than the list
    if window_size > len(nums):
        return None
    
    # Initialize current_window_sum to 0 before the loop
    current_window_sum = 0
    max_sum = float('-inf')  # Start with negative infinity to handle all-negative arrays
    
    # Slide the window through the entire array starting from index 0
    for i in range(len(nums)):
        # Add the current element to our window sum
        current_window_sum += nums[i]
        
        # If we have a full window, check if we should update max_sum
        if i >= window_size - 1:
            # Update max_sum if we found a larger sum
            if current_window_sum > max_sum:
                max_sum = current_window_sum
            
            # Remove the element that's sliding out of the window (leftmost)
            # Only do this after we've processed the first full window
            current_window_sum -= nums[i - (window_size - 1)]
    
    return max_sum

# Example usage
numbers = [1, 3, -2, 5, 3, -1, 2]
window = 3
result = sliding_window_example(numbers, window)
print(f"Maximum sum in any window of size {window}: {result}")