from typing import List

# Input: nums = [3,6,9,1]
# Output: 3
# Explanation: The sorted form of the array is [1,3,6,9], either (3,6) or (6,9) has the maximum difference 3.

class Solution:
    def maximumGap(self, nums: List[int]) -> int:
        if len(nums) < 2:
            return 0
        
        # Radix sort implementation
        maxVal = max(nums)
        exp = 1
        
        while maxVal // exp > 0:
            # Create buckets for current digit
            radixArray = [[], [], [], [], [], [], [], [], [], []]
            
            # Distribute numbers into buckets based on current digit
            while len(nums) > 0:
                val = nums.pop()
                radixIndex = (val // exp) % 10
                radixArray[radixIndex].append(val)
            
            # Collect numbers back in order
            for bucket in radixArray:
                while len(bucket) > 0:
                    val = bucket.pop(0)  # Remove from front to maintain order
                    nums.append(val)
            
            exp *= 10
        
        # Calculate maximum gap after sorting
        maxdiff = 0
        for i in range(1, len(nums)):
            diff = nums[i] - nums[i-1]
            if diff > maxdiff:
                maxdiff = diff
        
        return maxdiff