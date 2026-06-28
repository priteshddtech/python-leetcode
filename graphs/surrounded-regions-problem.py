"""
LeetCode #130 - Surrounded Regions
Difficulty: Medium
Category: Graphs
URL: https://leetcode.com/problems/surrounded-regions/

QUESTION:
    Capture 'O' regions completely surrounded by 'X'.
"""

def solve_surrounded_dfs(board: list[list[str]]) -> None:
    """
    Mark border-connected O's then flip

    Args:
        board: 2D board as a list of lists.
    """
    if not board:
        return
    rows, cols = len(board), len(board[0])

    def dfs(r, c):
        if r < 0 or c < 0 or r >= rows or c >= cols or board[r][c] != "O":
            return
        board[r][c] = "T"  # Temp mark safe O
        dfs(r+1,c); dfs(r-1,c); dfs(r,c+1); dfs(r,c-1)

    for r in range(rows):  # Border cells
        dfs(r, 0); dfs(r, cols-1)
    for c in range(cols):
        dfs(0, c); dfs(rows-1, c)
    for r in range(rows):  # Flip remaining
        for c in range(cols):
            if board[r][c] == "O":
                board[r][c] = "X"
            elif board[r][c] == "T":
                board[r][c] = "O"


# Best solution alias — used when this file is run directly
solve = solve_surrounded_dfs

if __name__ == "__main__":
    print("Running BEST solution: solve_surrounded_dfs\n")
    board = [["X","X","X","X"],["X","O","O","X"],["X","X","O","X"],["X","O","X","X"]]
    solve(board)
    print(f"  solved center O  [{'PASS' if board[1][1]=='X' else 'FAIL'}]")
