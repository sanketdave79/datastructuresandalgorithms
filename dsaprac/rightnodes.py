# Given the root of a binary tree, imagine yourself standing on the right side of it, return the values of the nodes you can see ordered from top to bottom.


# Example 1:

# Input: root = [1,2,3,null,5,null,4]

# Output: [1,3,4]


from typing import Optional, List

# Definition for a binary tree node.
class TreeNode:
    def __init__(self, val=0, left=None, right=None):
        self.val = val
        self.left = left
        self.right = right

class Solution:
    def rightSideView(self, root: Optional[TreeNode]) -> List[int]:
        if root is None:
            return []
        results = []
        
        def right_first_traversal(node, depth):  
            if node is None:
                return
            # Process current node first - if this depth hasn't been seen yet
            # this ensures the rightmost node is captured first
            if depth >= len(results):
                results.append(node.val)
            # Traverse right subtree first to ensure we see rightmost nodes
            right_first_traversal(node.right, depth + 1)
            # Then traverse left subtree
            right_first_traversal(node.left, depth + 1)
        
        right_first_traversal(root, 0)
        return results