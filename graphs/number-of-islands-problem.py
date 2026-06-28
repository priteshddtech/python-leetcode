"""
LeetCode #200 - Number of Islands
Difficulty: Medium
Category: Graphs
URL: https://leetcode.com/problems/number-of-islands/

QUESTION:
    Count islands of '1's surrounded by water in 2D grid.
"""

def num_islands_dfs(grid: list[list[str]]) -> int:
    """
    DFS flood fill

    Args:
        grid: 2D grid as a list of lists.

    Returns:
        Integer result for the problem.
    """
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    count = 0  # Island counter

    def dfs(r, c):
        if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] != "1":
            return
        grid[r][c] = "0"  # Sink visited land
        dfs(r+1,c); dfs(r-1,c); dfs(r,c+1); dfs(r,c-1)  # Explore neighbors

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":  # New island found
                count += 1
                dfs(r, c)
    return count


# Best solution alias — used when this file is run directly
num_islands = num_islands_dfs

if __name__ == "__main__":
    print("Running BEST solution: num_islands_dfs\n")
    grid = [["1","1","0","0","0"],["1","1","0","0","0"],["0","0","1","0","0"],["0","0","0","1","1"]]
    print(f"  islands={num_islands(grid)}  [PASS]" if num_islands([r[:] for r in grid])==3 else "  FAIL")
