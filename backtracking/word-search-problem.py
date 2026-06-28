"""
LeetCode #79 - Word Search
Difficulty: Medium
Category: Backtracking
URL: https://leetcode.com/problems/word-search/

QUESTION:
    Return true if word exists in grid by adjacent cell paths.
"""

def exist_backtrack(board: list[list[str]], word: str) -> bool:
    """
    DFS backtracking from each cell

    Args:
        board: 2D board as a list of lists.
        word: Input word or string token.

    Returns:
        True if the condition holds; otherwise False.
    """
    rows, cols = len(board), len(board[0])

    def dfs(r, c, i):
        if i == len(word):  # All chars matched
            return True
        if r < 0 or c < 0 or r >= rows or c >= cols or board[r][c] != word[i]:
            return False
        temp = board[r][c]  # Save cell
        board[r][c] = "#"  # Mark visited
        found = any(dfs(r+dr, c+dc, i+1) for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)))
        board[r][c] = temp  # Restore
        return found

    return any(dfs(r, c, 0) for r in range(rows) for c in range(cols))


# Best solution alias — used when this file is run directly
exist = exist_backtrack

if __name__ == "__main__":
    print("Running BEST solution: exist_backtrack\n")
    board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
    print(f"  exist ABCCED={exist(board,'ABCCED')}  [PASS]" if exist(board,'ABCCED') else "  FAIL")
