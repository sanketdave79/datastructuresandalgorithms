#!/usr/bin/env python3
"""
Simple  test for Sudoku solvers to isolate the issue
"""

from takeofftakeoff import SudokuSolver

# Test the Sudoku solver directly
solver = SudokuSolver()

# Create a simple test board
test_board = [
    [5, 3, 0, 0, 7, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 3],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0]
]

print("Testing Sudoku solver with simple board:")
print("Board:")
for row in test_board:
    print(f"  {row}")

try:
    result = solver.solve(test_board)
    print(f"Solution found: {result is not None}")
    if result:
        print("First 3 rows of solution:")
        for i, row in enumerate(result[:3]):
            print(f"  {i+1}: {row}")
except Exception as e:
    print(f"Error: {e}")
