# You are given an array of k linked-lists lists, each linked-list is sorted in ascending order.

# Merge all the linked-lists into one sorted linked-list and return it.

# Input: lists = [[1,4,5],[1,3,4],[2,6]]
# Output: [1,1,2,3,4,4,5,6]

from typing import List, Optional
import heapq

# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next
    
    def __lt__(self, other):
        """Make ListNode comparable for heap operations"""
        return self.val < other.val

class Solution:
    def mergeKLists(self, lists: List[Optional[ListNode]]) -> Optional[ListNode]:
        """
        Merge k sorted linked lists into one sorted linked list.
        
        Time Complexity: O(n log k) where n is total nodes, k is number of lists
        Space Complexity: O(k) for the heap
        
        Approach: Use min-heap to always extract the smallest current node
        """
        # Create a min-heap to store the current smallest node from each list
        min_heap = []
        
        # Step 1: Add the first node of each non-empty list to the heap
        for i, lst in enumerate(lists):
            if lst is not None:
                # Push tuple of (value, list_index, node) to handle duplicate values
                heapq.heappush(min_heap, lst)
        
        # Create dummy node to serve as the starting point of merged list
        dummy = ListNode(0)
        current = dummy
        
        # Step 2: Process nodes until heap is empty
        while min_heap:
            # Extract the smallest node from heap (O(log k) operation)
            smallest_node = heapq.heappop(min_heap)
            
            # Add this node to our merged list
            current.next = smallest_node
            current = current.next
            
            # If the extracted node has a next node, add it to the heap
            if smallest_node.next is not None:
                heapq.heappush(min_heap, smallest_node.next)
            
            # Important: Break the connection to avoid cycles in the heap
            smallest_node.next = None
        
        return dummy.next