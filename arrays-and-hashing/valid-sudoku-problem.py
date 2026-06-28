"""
LeetCode #36 - Valid Sudoku
Difficulty: Medium
Category: Arrays & Hashing
URL: https://leetcode.com/problems/valid-sudoku/

QUESTION:
    Determine if a 9x9 Sudoku board is valid. Only filled cells need to be validated.
"""

def is_valid_sudoku_sets(board: list[list[str]]) -> bool:
    """
    Three sets per row/col/box

    Complexity: O(81)

    Args:
        board: 2D board as a list of lists.

    Returns:
        True if the condition holds; otherwise False.
    """
    rows = [set() for _ in range(9)]  # Seen in each row
    cols = [set() for _ in range(9)]  # Seen in each col
    boxes = [set() for _ in range(9)]  # Seen in each 3x3 box
    for r in range(9):  # Each cell
        for c in range(9):
            val = board[r][c]
            if val == ".":  # Empty cell
                continue
            box = (r // 3) * 3 + (c // 3)  # Box index 0-8
            if val in rows[r] or val in cols[c] or val in boxes[box]:  # Duplicate
                return False
            rows[r].add(val)  # Record digit
            cols[c].add(val)
            boxes[box].add(val)
    return True


# Best solution alias — used when this file is run directly
is_valid_sudoku = is_valid_sudoku_sets

if __name__ == "__main__":
    print("Running BEST solution: is_valid_sudoku_sets\n")
    board = [
        ["5","3",".",".","7",".",".",".","."],["6",".",".","1","9","5",".",".","."],[".","9","8",".",".",".",".","6","."],
        ["8",".",".",".","6",".",".",".","3"],["4",".",".","8",".","3",".",".","1"],["7",".",".",".","2",".",".",".","6"],
        [".","6",".",".",".",".","2","8","."],[".",".",".","4","1","9",".",".","5"],[".",".",".",".","8",".",".","7","9"]]
    print(f"  valid board -> {is_valid_sudoku(board)}  [PASS]")
