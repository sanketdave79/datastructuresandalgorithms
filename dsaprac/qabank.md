# DSA Question Bank - 54 Essential Interview Questions

## Table of Contents
1. [Arrays & Strings](#arrays--strings-6-questions)
2. [Linked Lists](#linked-lists-6-questions)
3. [Stacks & Queues](#stacks--queues-6-questions)
4. [Trees & Binary Search Trees](#trees--binary-search-trees-6-questions)
5. [Heaps & Priority Queues](#heaps--priority-queues-6-questions)
6. [Hash Tables & Hashing](#hash-tables--hashing-6-questions)
7. [Graphs](#graphs-6-questions)
8. [Dynamic Programming](#dynamic-programming-6-questions)
9. [Advanced Data Structures](#advanced-data-structures-6-questions)

---

## Arrays & Strings (6 Questions)

### Q1 - Two Sum Problem
**Question**: Given an array of integers and a target sum, find two numbers that add up to the target.

**Answer**: Use a hash map to store complements while iterating through the array once.

**Data Structure**: Hash Map (Dictionary)

**Algorithm**: Single-pass complement lookup with O(n) time complexity.

### Q2 - Longest Substring Without Repeating Characters
**Question**: Find the length of the longest substring without repeating characters.

**Answer**: Use sliding window technique with hash set to track current window characters.

**Data Structure**: Hash Set + Two Pointers

**Algorithm**: Sliding window with O(n) time and O(min(n,m)) space.

### Q3 - Container With Most Water
**Question**: Find two lines that form a container with the most water.

**Answer**: Use two-pointer approach starting from both ends, moving inward based on height comparison.

**Data Structure**: Array with Two Pointers

**Algorithm**: Two-pointer greedy approach with O(n) time.

### Q4 - Product of Array Except Self
**Question**: Return an array where each element is the product of all other elements except itself.

**Answer**: Compute prefix and suffix products in two passes without using division.

**Data Structure**: Array

**Algorithm**: Prefix-suffix product calculation with O(n) time and O(1) extra space.

### Q5 - Merge Intervals
**Question**: Merge overlapping intervals in a collection of intervals.

**Answer**: Sort intervals by start time, then merge overlapping intervals iteratively.

**Data Structure**: Array of Intervals

**Algorithm**: Sort and merge with O(n log n) time due to sorting.

### Q6 - Trapping Rain Water
**Question**: Calculate how much water can be trapped between bars of different heights.

**Answer**: Use two-pointer approach to track left and right max heights while calculating trapped water.

**Data Structure**: Array with Two Pointers

**Algorithm**: Two-pointer height tracking with O(n) time and O(1) space.

---

## Linked Lists (6 Questions)

### Q7 - Reverse Linked List
**Question**: Reverse a singly linked list.

**Answer**: Iterate through the list, reversing the next pointer of each node.

**Data Structure**: Singly Linked List

**Algorithm**: Iterative pointer reversal with O(n) time and O(1) space.

### Q8 - Detect Cycle in Linked List
**Question**: Determine if a linked list has a cycle.

**Answer**: Use Floyd's Tortoise and Hare algorithm with two pointers moving at different speeds.

**Data Structure**: Singly Linked List

**Algorithm**: Two-pointer cycle detection with O(n) time and O(1) space.

### Q9 - Merge Two Sorted Lists
**Question**: Merge two sorted linked lists into one sorted list.

**Answer**: Use dummy node approach to build merged list by comparing nodes.

**Data Structure**: Singly Linked List

**Algorithm**: Iterative merging with O(n+m) time and O(1) space.

### Q10 - Add Two Numbers as Linked Lists
**Question**: Add two numbers represented by linked lists where each node contains a digit.

**Answer**: Traverse both lists simultaneously, handling carry and building result list.

**Data Structure**: Singly Linked List

**Algorithm**: Digit-by-digit addition with carry handling, O(max(n,m)) time.

### Q11 - Remove Nth Node From End
**Question**: Remove the nth node from the end of a linked list.

**Answer**: Use two pointers with n-distance between them to find the target node.

**Data Structure**: Singly Linked List

**Algorithm**: Two-pointer deletion with O(n) time and O(1) space.

### Q12 - Intersection of Two Linked Lists
**Question**: Find the intersection point of two linked lists.

**Answer**: Align lists by length, then traverse simultaneously to find intersection.

**Data Structure**: Singly Linked List

**Algorithm**: Length alignment and parallel traversal with O(n+m) time.

---

## Stacks & Queues (6 Questions)

### Q13 - Valid Parentheses
**Question**: Check if a string of parentheses is valid.

**Answer**: Use stack to push opening brackets and match with closing brackets.

**Data Structure**: Stack

**Algorithm**: Bracket matching with stack, O(n) time and O(n) space.

### Q14 - Implement Queue Using Stacks
**Question**: Implement a FIFO queue using only LIFO stacks.

**Answer**: Use two stacks - one for enqueue, one for dequeue with transfer operation.

**Data Structure**: Two Stacks

**Algorithm**: Amortized O(1) operations with stack transfer.

### Q15 - Min Stack
**Question**: Design a stack that supports push, pop, and retrieving minimum element in O(1).

**Answer**: Use auxiliary stack to track minimum values at each level.

**Data Structure**: Stack + Auxiliary Stack

**Algorithm**: Parallel minimum tracking with O(1) operations.

### Q16 - Evaluate Reverse Polish Notation
**Question**: Evaluate expressions in Reverse Polish Notation (postfix).

**Answer**: Use stack to push operands and perform operations when encountering operators.

**Data Structure**: Stack

**Algorithm**: Operand stack with immediate operation execution, O(n) time.

### Q17 - Sliding Window Maximum
**Question**: Find maximum value in each sliding window of size k.

**Answer**: Use deque to maintain decreasing order of elements in current window.

**Data Structure**: Deque

**Algorithm**: Monotonic deque with O(n) time and O(k) space.

### Q18 - Design Browser History
**Question**: Implement browser history with back and forward navigation.

**Answer**: Use two stacks to manage back and forward history.

**Data Structure**: Two Stacks

**Algorithm**: Stack-based navigation with O(1) operations.

---

## Trees & Binary Search Trees (6 Questions)

### Q19 - Maximum Depth of Binary Tree
**Question**: Find the maximum depth of a binary tree.

**Answer**: Use recursive DFS or iterative BFS to calculate depth.

**Data Structure**: Binary Tree

**Algorithm**: Recursive depth calculation with O(n) time and O(h) space.

### Q20 - Validate Binary Search Tree
**Question**: Check if a binary tree is a valid BST.

**Answer**: Use recursive validation with min/max bounds for each node.

**Data Structure**: Binary Search Tree

**Algorithm**: Range validation with O(n) time and O(h) space.

### Q21 - Lowest Common Ancestor
**Question**: Find the lowest common ancestor of two nodes in a binary tree.

**Answer**: Use recursive approach to find LCA by searching in both subtrees.

**Data Structure**: Binary Tree

**Algorithm**: Recursive tree search with O(n) time and O(h) space.

### Q22 - Binary Tree Level Order Traversal
**Question**: Perform level order traversal of a binary tree.

**Answer**: Use queue to process nodes level by level.

**Data Structure**: Binary Tree + Queue

**Algorithm**: BFS traversal with O(n) time and O(w) space where w is max width.

### Q23 - Kth Smallest Element in BST
**Question**: Find the kth smallest element in a BST.

**Answer**: Use in-order traversal to visit nodes in sorted order.

**Data Structure**: Binary Search Tree

**Algorithm**: In-order traversal with counter, O(h+k) time.

### Q24 - Serialize and Deserialize Binary Tree
**Question**: Convert a binary tree to string and back.

**Answer**: Use pre-order traversal with null markers for serialization.

**Data Structure**: Binary Tree

**Algorithm**: Pre-order serialization with O(n) time and space.

---

## Heaps & Priority Queues (6 Questions)

### Q25 - Find Kth Largest Element
**Question**: Find the kth largest element in an unsorted array.

**Answer**: Use min-heap of size k to maintain k largest elements.

**Data Structure**: Min-Heap

**Algorithm**: Heap maintenance with O(n log k) time and O(k) space.

### Q26 - Merge K Sorted Lists
**Question**: Merge k sorted linked lists into one sorted list.

**Answer**: Use min-heap to always extract the smallest available element.

**Data Structure**: Min-Heap + Linked Lists

**Algorithm**: Heap-based merging with O(n log k) time.

### Q27 - Top K Frequent Elements
**Question**: Find the k most frequent elements in an array.

**Answer**: Use hash map for frequency count and min-heap for top k.

**Data Structure**: Hash Map + Min-Heap

**Algorithm**: Frequency counting with heap selection, O(n log k) time.

### Q28 - Find Median from Data Stream
**Question**: Design a data structure to find median from a data stream.

**Answer**: Use two heaps - max-heap for lower half, min-heap for upper half.

**Data Structure**: Max-Heap + Min-Heap

**Algorithm**: Balanced heap approach with O(log n) insertion and O(1) median access.

### Q29 - Sliding Window Median
**Question**: Find median in each sliding window of an array.

**Answer**: Use two heaps with lazy deletion to maintain window elements.

**Data Structure**: Two Heaps + Hash Map

**Algorithm**: Balanced heaps with O(n log k) time.

### Q30 - Maximum Sum Combination
**Question**: Find K pairs with largest sums from two sorted arrays.

**Answer**: Use max-heap with visited set to avoid duplicates.

**Data Structure**: Max-Heap + Hash Set

**Algorithm**: Heap-based pair generation with O(k log k) time.

---

## Hash Tables & Hashing (6 Questions)

### Q31 - Two Sum with Hash Table
**Question**: Find two numbers that sum to target using hash table.

**Answer**: Store complements in hash map while iterating through array.

**Data Structure**: Hash Table

**Algorithm**: Single-pass complement lookup with O(n) time and O(n) space.

### Q32 - Longest Consecutive Sequence
**Question**: Find the length of the longest consecutive elements sequence.

**Answer**: Use hash set to check sequence starts and expand forward.

**Data Structure**: Hash Set

**Algorithm**: Set-based sequence detection with O(n) time.

### Q33 - Group Anagrams
**Question**: Group an array of strings by anagrams.

**Answer**: Use sorted string as key in hash map to group anagrams.

**Data Structure**: Hash Map

**Algorithm**: String sorting and grouping with O(n*k log k) time.

### Q34 - LRU Cache Implementation
**Question**: Design LRU cache with get and put operations.

**Answer**: Use hash map for O(1) access and doubly linked list for order.

**Data Structure**: Hash Map + Doubly Linked List

**Algorithm**: Ordered hash map with O(1) operations.

### Q35 - First Unique Character
**Question**: Find the first non-repeating character in a string.

**Answer**: Use hash map to count frequencies, then scan for first unique.

**Data Structure**: Hash Map

**Algorithm**: Two-pass frequency counting with O(n) time.

### Q36 - Word Pattern
**Question**: Check if string follows a given pattern.

**Answer**: Use two hash maps to maintain bijection between pattern and words.

**Data Structure**: Two Hash Maps

**Algorithm**: Bijection checking with O(n) time and O(m) space.

---

## Graphs (6 Questions)

### Q37 - Number of Islands
**Question**: Count the number of islands in a 2D grid.

**Answer**: Use DFS or BFS to explore and mark visited islands.

**Data Structure**: 2D Grid

**Algorithm**: Graph traversal with O(m*n) time and O(m*n) space for visited.

### Q38 - Clone Graph
**Question**: Create a deep copy of a connected undirected graph.

**Answer**: Use BFS or DFS with hash map to map original to cloned nodes.

**Data Structure**: Graph + Hash Map

**Algorithm**: Graph traversal with cloning, O(V+E) time.

### Q39 - Course Schedule
**Question**: Determine if you can finish all courses given prerequisites.

**Answer**: Use DFS cycle detection or Kahn's algorithm for topological sort.

**Data Structure**: Directed Graph

**Algorithm**: Topological sort with O(V+E) time.

### Q40 - Dijkstra's Shortest Path
**Question**: Find shortest path from source to all vertices in weighted graph.

**Answer**: Use priority queue to select minimum distance vertex in each step.

**Data Structure**: Weighted Graph + Priority Queue

**Algorithm**: Dijkstra's algorithm with O((V+E) log V) time.

### Q41 - Word Ladder
**Question**: Find shortest transformation sequence from beginWord to endWord.

**Answer**: Use BFS with word pattern generation to find shortest path.

**Data Structure**: Graph + BFS

**Algorithm**: BFS on word graph with O(n*m^2) time.

### Q42 - Connected Components
**Question**: Find all connected components in an undirected graph.

**Answer**: Use DFS or BFS to explore and mark each component.

**Data Structure**: Undirected Graph

**Algorithm**: Graph traversal with O(V+E) time.

---

## Dynamic Programming (6 Questions)

### Q43 - Climbing Stairs
**Question**: Count ways to climb n stairs taking 1 or 2 steps at a time.

**Answer**: Use DP where dp[i] = dp[i-1] + dp[i-2].

**Data Structure**: Array

**Algorithm**: Fibonacci DP with O(n) time and O(1) space.

### Q44 - House Robber
**Question**: Find maximum amount that can be robbed without robbing adjacent houses.

**Answer**: Use DP where dp[i] = max(dp[i-1], dp[i-2] + nums[i]).

**Data Structure**: Array

**Algorithm**: Maximum non-adjacent sum DP with O(n) time.

### Q45 - Longest Increasing Subsequence
**Question**: Find length of longest strictly increasing subsequence.

**Answer**: Use patience sorting approach with binary search for O(n log n).

**Data Structure**: Array

**Algorithm**: Binary search DP with O(n log n) time.

### Q46 - 0/1 Knapsack Problem
**Question**: Find maximum value that can be carried in knapsack with weight limit.

**Answer**: Use 2D DP table where dp[i][w] represents max value with first i items.

**Data Structure**: 2D Array

**Algorithm**: Classic knapsack DP with O(n*W) time and space.

### Q47 - Coin Change
**Question**: Find minimum number of coins to make up a given amount.

**Answer**: Use DP where dp[i] = min(dp[i-coin] + 1) for all coins.

**Data Structure**: Array

**Algorithm**: Unbounded knapsack DP with O(n*amount) time.

### Q48 - Edit Distance
**Question**: Find minimum operations to convert one string to another.

**Answer**: Use DP where dp[i][j] represents edit distance for prefixes.

**Data Structure**: 2D Array

**Algorithm**: String edit DP with O(m*n) time and space.

---

## Advanced Data Structures (6 Questions)

### Q49 - Implement Trie
**Question**: Implement a trie (prefix tree) with insert, search, and startsWith operations.

**Answer**: Use tree structure where each node has children for each character.

**Data Structure**: Trie (Prefix Tree)

**Algorithm**: Tree traversal with character matching, O(m) time per operation.

### Q50 - Range Sum Query 2D
**Question**: Design a data structure for efficient 2D range sum queries.

**Answer**: Use prefix sum matrix to answer queries in O(1) time.

**Data Structure**: 2D Prefix Sum Array

**Algorithm**: Precomputed prefix sums with O(m*n) preprocessing and O(1) queries.

### Q51 - Design Add and Search Words Data Structure
**Question**: Design a data structure to add words and search with wildcards.

**Answer**: Use trie with DFS for wildcard character matching.

**Data Structure**: Trie with DFS

**Algorithm**: Trie traversal with backtracking for wildcards.

### Q52 - Find Median in a Stream (Advanced)
**Question**: Design optimized data structure for median in large data streams.

**Answer**: Use order statistics tree or balanced BST with rank tracking.

**Data Structure**: Order Statistics Tree

**Algorithm**: Balanced tree with O(log n) operations.

### Q53 - Range Minimum Query
**Question**: Design data structure for efficient range minimum queries.

**Answer**: Use segment tree or sparse table for RMQ operations.

**Data Structure**: Segment Tree

**Algorithm**: Tree-based range queries with O(log n) query time.

### Q54 - LRU Cache with O(1) Operations
**Question**: Implement LRU cache with guaranteed O(1) get and put operations.

**Answer**: Use custom hash map with doubly linked list for perfect O(1) operations.

**Data Structure**: Custom Hash Map + Doubly Linked List

**Algorithm**: Ordered hash map with guaranteed O(1) complexity.

---

## Complexity Analysis Summary

| Section | Time Complexity Range | Space Complexity Range |
|---------|----------------------|------------------------|
| Arrays & Strings | O(n) to O(n log n) | O(1) to O(n) |
| Linked Lists | O(n) | O(1) to O(n) |
| Stacks & Queues | O(n) | O(n) |
| Trees & BSTs | O(n) to O(log n) | O(h) to O(n) |
| Heaps & Priority Queues | O(n log k) to O(log n) | O(k) to O(n) |
| Hash Tables & Hashing | O(n) | O(n) |
| Graphs | O(V+E) | O(V+E) |
| Dynamic Programming | O(n) to O(n*m) | O(n) to O(n*m) |
| Advanced Structures | O(log n) to O(1) | O(n) |

## Interview Preparation Tips

1. **Master the Basics**: Ensure you understand time/space complexity thoroughly
2. **Practice Implementation**: Code each data structure from scratch
3. **Understand Trade-offs**: Know when to use which data structure
4. **Edge Cases**: Always consider empty inputs, single elements, and large inputs
5. **Optimization**: Think about improving naive solutions
6. **Communication**: Explain your thought process clearly during interviews

---

*This question bank covers 54 essential DSA interview questions distributed evenly across 9 major categories, providing comprehensive preparation for technical interviews.*
