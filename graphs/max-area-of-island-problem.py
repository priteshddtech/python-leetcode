"""
LeetCode #695 - Max Area of Island
Difficulty: Medium
Category: Graphs
URL: https://leetcode.com/problems/max-area-of-island/

QUESTION:
    Return maximum area of an island in binary grid.
"""

def max_area_of_island_dfs(grid: list[list[int]]) -> int:
    """
    DFS area count

    Args:
        grid: 2D grid as a list of lists.

    Returns:
        Integer result for the problem.
    """
    rows, cols = len(grid), len(grid[0])
    best = 0  # Largest island

    def dfs(r, c):
        if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == 0:
            return 0
        grid[r][c] = 0  # Mark visited
        return 1 + dfs(r+1,c) + dfs(r-1,c) + dfs(r,c+1) + dfs(r,c-1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                best = max(best, dfs(r, c))
    return best


# Best solution alias — used when this file is run directly
max_area_of_island = max_area_of_island_dfs

if __name__ == "__main__":
    print("Running BEST solution: max_area_of_island_dfs\n")
    grid = [[1,1,0,0,0],[1,1,0,0,0],[0,0,0,1,1]]
    result = max_area_of_island(grid)
    print(f"  max area={result}  [{'PASS' if result==4 else 'FAIL'}]")
