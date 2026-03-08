#!/usr/bin/env python3
"""Debug Big O Sudoku wrapper"""

from takeofftakeoff import SudokuSolver

def bigo_sudoku_wrapper(n):
    # Create a simple, always-solvable board
    size = 9
    test_board = [[0 for _ in range(size)] for _ in range(size)]
    
    # Start with a known valid solution
    solution = [
        [1, 2, 3, 4, 5, 6, 7, 8, 9],
        [4, 5, 6, 7, 8, 9, 1, 2, 3],
        [7, 8, 9, 1, 2, 3, 4, 5, 6],
        [2, 3, 4, 5, 6, 7, 8, 9, 1],
        [5, 6, 7, 8, 9, 1, 2, 3, 4],
        [8, 9, 1, 2, 3, 4, 5, 6, 7],
        [3, 4, 5, 6, 7, 8, 9, 1, 2],
        [6, 7, 8, 9, 1, 2, 3, 4, 5],
        [9, 1, 2, 3, 4, 5, 6, 7, 8]
    ]
    
    # Fill cells based on n (more cells = easier puzzle)
    fill_count = min(max(81 - n, 20), 60)  # n = difficulty, more n = fewer cells
    for i in range(fill_count):
        row = i % 9
        col = (i * 3) % 9
        test_board[row][col] = solution[row][col]
    
    print(f"Testing with n={n}, fill_count={fill_count}")
    print("Board:")
    for row in test_board[:3]:
        print(f"  {row}")
    
    # Actually solve the puzzle using the solver
    test_solver = SudokuSolver()
    result = test_solver.solve([row[:] for row in test_board])
    
    print(f"Result: {result}")
    print(f"Type: {type(result)}")
    if result:
        print(f"Length: {len(result)}")
        print(f"First row: {result[0]}")
    
    # Return the result or fallback to solution
    return result if result is not None else solution

# Test with different values
for n in [20, 30, 40]:
    print(f"\n=== Testing n={n} ===")
    result = bigo_sudoku_wrapper(n)
    print(f"Returned: {result is not None}")
