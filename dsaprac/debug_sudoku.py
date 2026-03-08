#!/usr/bin/env python3
"""Debug Sudoku solver Big O analysis"""

from takeofftakeoff import SudokuSolver

# Test the easy board
easy_board = [
    [5, 3, 0, 0, 7, 0, 0, 0, 0],
    [6, 0, 0, 1, 9, 5, 0, 0, 0],
    [0, 9, 8, 0, 0, 0, 0, 3, 0],
    [8, 0, 0, 0, 6, 0, 0, 0, 3],
    [4, 0, 0, 8, 0, 3, 0, 0, 1],
    [7, 0, 0, 0, 2, 8, 0, 0, 6],
    [0, 0, 2, 0, 0, 0, 6, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0],
    [0, 0, 0, 0, 0, 0, 0, 0, 0]
]

# Test the medium board
medium_board = [
    [0, 0, 0, 2, 6, 0, 7, 0, 1],
    [6, 8, 0, 0, 7, 0, 0, 9, 0],
    [1, 9, 0, 0, 0, 4, 5, 0, 0],
    [8, 2, 0, 1, 0, 0, 0, 4, 0],
    [0, 0, 4, 6, 0, 2, 9, 0, 0],
    [0, 5, 0, 0, 0, 3, 0, 2, 8],
    [0, 0, 9, 3, 0, 0, 0, 7, 4],
    [0, 4, 0, 0, 5, 0, 0, 3, 6],
    [7, 0, 3, 0, 1, 8, 0, 0, 0]
]

solver = SudokuSolver()

print("Testing easy board:")
result1 = solver.solve([row[:] for row in easy_board])
print(f"Result: {result1}")
print(f"Type: {type(result1)}")
if result1:
    print(f"Length: {len(result1)}")
    print(f"First row: {result1[0]}")

print("\nTesting medium board:")
result2 = solver.solve([row[:] for row in medium_board])
print(f"Result: {result2}")
print(f"Type: {type(result2)}")
if result2:
    print(f"Length: {len(result2)}")
    print(f"First row: {result2[0]}")
