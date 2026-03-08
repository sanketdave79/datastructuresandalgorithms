from typing import List

# Given n pairs of parentheses, write a function to generate all combinations of well-formed parentheses. Use Backtracking for this problem.

class Solution:
    def generateParenthesis(self, n: int) -> List[str]:
        """
        Generate all combinations of well-formed parentheses using backtracking.
        
        Time Complexity: O(4^n / sqrt(n)) - Catalan number of valid combinations
        Space Complexity: O(n) for recursion stack + O(4^n / sqrt(n)) for result storage
        
        Args:
            n: Number of pairs of parentheses
            
        Returns:
            List of all valid combinations of well-formed parentheses
        """
        # initialize the result list to store all valid combinations
        result = []
        # initialize the stack to build current combination (acts as a path in backtracking)
        stack = []
        # initialize the left and right count to track parentheses balance
        left = 0
        right = 0
        
        # write backtrack function for this problem
        def backtrack(result, stack, left, right, n):
            """
            Recursive backtracking function to explore all valid combinations.
            
            The key insight: we can only add ')' if there are more '(' than ')'
            already in the current combination to maintain well-formed property.
            """
            # Base case: when we have used all parentheses (2*n characters)
            # This is when we've found a complete valid combination
            if len(stack) == 2 * n:
                result.append("".join(stack))  # Convert stack to string and add to result
                return
            
            # Decision 1: Add opening parenthesis if we haven't used all left parentheses
            if left < n:
                # Make choice: add '(' to current path
                stack.append("(")
                # Explore: recursively continue with updated counts
                backtrack(result, stack, left + 1, right, n)
                # Backtrack: remove the choice to explore other possibilities
                stack.pop()
            
            # Decision 2: Add closing parenthesis if it won't make the string invalid
            # We can only add ')' if we have more '(' than ')' in current combination
            if right < left:
                # Make choice: add ')' to current path
                stack.append(")")
                # Explore: recursively continue with updated counts
                backtrack(result, stack, left, right + 1, n)
                # Backtrack: remove the choice to explore other possibilities
                stack.pop()

        # call the helper function
        backtrack(result, stack, left, right, n)
        return result
