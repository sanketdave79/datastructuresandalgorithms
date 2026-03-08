# Definition for singly-linked list node
class ListNode(object):
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next

class Solution(object):
    def sortList(self, head):
        """
        Sort linked list using merge sort algorithm.
        Time Complexity: O(n log n) - divide list in half (log n) and merge (n) at each level
        Space Complexity: O(log n) - recursion stack depth for splitting
        """
        # Base case: empty list or single node is already sorted
        if not head or not head.next:
            return head
        
        # Use tortoise and hare algorithm to find middle of list
        slow_pointer, fast_pointer = head, head
        middle_node = None
        
        # Fast pointer moves 2x speed, slow moves 1x speed
        # When fast reaches end, slow is at middle
        while fast_pointer and fast_pointer.next:
            middle_node = slow_pointer
            slow_pointer = slow_pointer.next
            fast_pointer = fast_pointer.next.next
        
        # Split list into two halves by breaking the link
        middle_node.next = None
        
        # Recursively sort left and right halves
        left_sorted = self.sortList(head)
        right_sorted = self.sortList(slow_pointer)
        
        # Merge the two sorted halves
        return self.merge(left_sorted, right_sorted)

    def merge(self, left_list, right_list):
        """
        Merge two sorted linked lists into one sorted list.
        Time Complexity: O(n) - visit each node exactly once
        Space Complexity: O(1) - only using constant extra space
        """
        # Initialize sorted head and current pointer
        sorted_head = None
        current_node = None
        
        # Find the head of the merged list
        if left_list and right_list:
            if left_list.val < right_list.val:
                sorted_head = left_list
                left_list = left_list.next
            else:
                sorted_head = right_list
                right_list = right_list.next
            current_node = sorted_head
        elif left_list:
            return left_list
        else:
            return right_list
        
        # Merge remaining nodes
        while left_list and right_list:
            if left_list.val < right_list.val:
                current_node.next = left_list
                left_list = left_list.next
            else:
                current_node.next = right_list
                right_list = right_list.next
            current_node = current_node.next
        
        # Append remaining nodes from whichever list still has elements
        if left_list: 
            current_node.next = left_list
        if right_list: 
            current_node.next = right_list
        
        # Return the merged list head
        return sorted_head