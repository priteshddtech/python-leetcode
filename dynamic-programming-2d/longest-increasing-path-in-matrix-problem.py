"""
LeetCode #329 - Longest Increasing Path in a Matrix
Difficulty: Hard
Category: Dynamic Programming (2D)
URL: https://leetcode.com/problems/longest-increasing-path-in-a-matrix/

QUESTION:
    Longest increasing path in matrix (4-directional).
"""

def longest_increasing_path_dfs(matrix: list[list[int]]) -> int:
    """
    DFS + memo

    Args:
        matrix: 2D matrix as a list of lists.

    Returns:
        Integer result for the problem.
    """
    if not matrix:
        return 0
    rows, cols = len(matrix), len(matrix[0])
    memo = {}  # (r,c) -> best path from cell

    def dfs(r, c):
        if (r, c) in memo:
            return memo[(r, c)]
        best = 1  # At least this cell
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]:
                best = max(best, 1 + dfs(nr, nc))
        memo[(r, c)] = best
        return best

    return max(dfs(r, c) for r in range(rows) for c in range(cols))


# Best solution alias — used when this file is run directly
longest_increasing_path = longest_increasing_path_dfs

if __name__ == "__main__":
    print("Running BEST solution: longest_increasing_path_dfs\n")
    print(f"  lip={longest_increasing_path([[9,9,4],[6,6,8],[2,1,1]])}  [PASS]" if longest_increasing_path([[9,9,4],[6,6,8],[2,1,1]])==4 else "  FAIL")
