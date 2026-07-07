"""
Basic Sudoku Solver using Backtracking Algorithm

This implementation solves a 9x9 Sudoku puzzle using a recursive backtracking approach.
Empty cells are represented by 0.
"""

def is_valid(board, row, col, num):
    """
    Check if placing num at board[row][col] is valid according to Sudoku rules.
    
    Args:
        board: 9x9 2D list representing the Sudoku board
        row: row index (0-8)
        col: column index (0-8)
        num: number to place (1-9)
    
    Returns:
        bool: True if placement is valid, False otherwise
    """
    # Check if num already exists in the row
    if num in board[row]:
        return False
    
    # Check if num already exists in the column
    for i in range(9):
        if board[i][col] == num:
            return False
    
    # Check if num already exists in the 3x3 box
    box_row_start = (row // 3) * 3
    box_col_start = (col // 3) * 3
    
    for i in range(box_row_start, box_row_start + 3):
        for j in range(box_col_start, box_col_start + 3):
            if board[i][j] == num:
                return False
    
    return True


def find_empty_cell(board):
    """
    Find the next empty cell (containing 0) in the board.
    
    Args:
        board: 9x9 2D list representing the Sudoku board
    
    Returns:
        tuple: (row, col) of empty cell, or None if board is full
    """
    for i in range(9):
        for j in range(9):
            if board[i][j] == 0:
                return (i, j)
    return None


def solve_sudoku(board):
    """
    Solve the Sudoku puzzle using backtracking algorithm.
    
    Args:
        board: 9x9 2D list representing the Sudoku board (modified in place)
    
    Returns:
        bool: True if solution found, False if no solution exists
    """
    # Find next empty cell
    empty = find_empty_cell(board)
    
    # If no empty cells, puzzle is solved
    if not empty:
        return True
    
    row, col = empty
    
    # Try placing digits 1-9
    for num in range(1, 10):
        if is_valid(board, row, col, num):
            # Place the number
            board[row][col] = num
            
            # Recursively try to solve the rest
            if solve_sudoku(board):
                return True
            
            # If placing num didn't lead to solution, backtrack
            board[row][col] = 0
    
    # No valid number found, trigger backtracking
    return False


def print_board(board):
    """
    Pretty print the Sudoku board.
    
    Args:
        board: 9x9 2D list representing the Sudoku board
    """
    for i in range(9):
        if i % 3 == 0 and i != 0:
            print("-" * 21)
        
        for j in range(9):
            if j % 3 == 0 and j != 0:
                print("|", end=" ")
            
            if j == 8:
                print(board[i][j])
            else:
                print(str(board[i][j]) + " ", end="")


# Example usage
if __name__ == "__main__":
    # Example Sudoku puzzle (0 represents empty cells)
    puzzle = [
        [5, 3, 0, 0, 7, 0, 0, 0, 0],
        [6, 0, 0, 1, 9, 5, 0, 0, 0],
        [0, 9, 8, 0, 0, 0, 0, 6, 0],
        [8, 0, 0, 0, 6, 0, 0, 0, 3],
        [4, 0, 0, 8, 0, 3, 0, 0, 1],
        [7, 0, 0, 0, 2, 0, 0, 0, 6],
        [0, 6, 0, 0, 0, 0, 2, 8, 0],
        [0, 0, 0, 4, 1, 9, 0, 0, 5],
        [0, 0, 0, 0, 8, 0, 0, 7, 9]
    ]
    
    print("Original Sudoku puzzle:")
    print_board(puzzle)
    
    if solve_sudoku(puzzle):
        print("\n\nSolved Sudoku puzzle:")
        print_board(puzzle)
    else:
        print("\n\nNo solution exists for this puzzle.")
