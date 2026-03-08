# Definition for singly-linked list.
class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution(object):
    def insertionSortList(self, head):
        """
        Sort a linked list using insertion sort algorithm.
        Time Complexity: O(n^2) in worst case, O(n) in best case (already sorted)
        Space Complexity: O(1) - sorting in place
        """
        # Edge cases: empty list or single node list is already sorted
        if not head or not head.next:
            return head
        
        # Create a dummy node that points to the head of the sorted portion
        # This helps handle insertions at the beginning of the sorted list
        sorted_head = ListNode(-float('inf'))
        sorted_head.next = head
        
        # current_node points to the last node of the sorted portion
        current_node = head
        
        # Iterate through the list until we reach the end
        while current_node and current_node.next:
            # If the next node is already in correct order, just move forward
            if current_node.next.val >= current_node.val:
                current_node = current_node.next
            else:
                # Store the node that needs to be inserted in the correct position
                node_to_insert = current_node.next
                
                # Remove the node from its current position
                current_node.next = node_to_insert.next
                
                # Find the correct position to insert the node in the sorted portion
                # Start from the dummy node and move forward until we find the right spot
                insertion_point = sorted_head
                while insertion_point.next.val < node_to_insert.val:
                    insertion_point = insertion_point.next
                
                # Insert the node at the correct position
                node_to_insert.next = insertion_point.next
                insertion_point.next = node_to_insert
        
        # Return the head of the sorted list (skip the dummy node)
        return sorted_head.next
