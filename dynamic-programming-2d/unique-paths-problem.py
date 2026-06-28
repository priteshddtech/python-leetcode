"""
LeetCode #62 - Unique Paths
Difficulty: Medium
Category: Dynamic Programming (2D)
URL: https://leetcode.com/problems/unique-paths/

QUESTION:
    Robot from top-left to bottom-right; only right/down moves.
"""

def unique_paths_dp(m: int, n: int) -> int:
    """
    1D rolling DP

    Complexity: O(m*n)

    Args:
        m: Number of rows.
        n: Size or count parameter.

    Returns:
        Integer result for the problem.
    """
    row = [1] * n  # Ways to reach each cell in current row
    for _ in range(1, m):  # Each row below first
        for j in range(1, n):  # Can only come from left or above
            row[j] += row[j - 1]  # left + above (row[j] was above)
    return row[-1]


# Best solution alias — used when this file is run directly
unique_paths = unique_paths_dp

if __name__ == "__main__":
    print("Running BEST solution: unique_paths_dp\n")
    print(f"  paths={unique_paths(3,7)}  [PASS]" if unique_paths(3,7)==28 else "  FAIL")
