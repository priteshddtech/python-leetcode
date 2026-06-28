"""
LeetCode #51 - N Queens
Difficulty: Hard
Category: Backtracking
URL: https://leetcode.com/problems/n-queens/

QUESTION:
    Place n queens on n×n board so no two attack each other.
"""

def solve_n_queens(n: int) -> list[list[str]]:
    """
    Backtracking with column/diag sets

    Args:
        n: Size or count parameter.

    Returns:
        List of string lists.
    """
    result = []  # Board configurations
    cols, diag1, diag2 = set(), set(), set()  # Occupied tracks
    board = [["."] * n for _ in range(n)]  # Mutable board

    def backtrack(row):
        if row == n:  # All rows placed
            result.append(["".join(r) for r in board])
            return
        for col in range(n):  # Try each column
            d1, d2 = row - col, row + col  # Diagonal keys
            if col in cols or d1 in diag1 or d2 in diag2:
                continue
            cols.add(col); diag1.add(d1); diag2.add(d2)  # Place queen
            board[row][col] = "Q"
            backtrack(row + 1)
            board[row][col] = "."  # Remove queen
            cols.remove(col); diag1.remove(d1); diag2.remove(d2)

    backtrack(0)
    return result


# Best solution alias — used when this file is run directly
solve_n_queens = solve_n_queens

if __name__ == "__main__":
    print("Running BEST solution: solve_n_queens\n")
    result = solve_n_queens(4)
    print(f"  n=4 solutions={len(result)}  [{'PASS' if len(result)==2 else 'FAIL'}]")
