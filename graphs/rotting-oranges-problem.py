"""
LeetCode #994 - Rotting Oranges
Difficulty: Medium
Category: Graphs
URL: https://leetcode.com/problems/rotting-oranges/

QUESTION:
    Return minutes until no fresh orange remains, or -1 if impossible.
"""

def oranges_rotting_bfs(grid: list[list[int]]) -> int:
    """
    Multi-source BFS

    Args:
        grid: 2D grid as a list of lists.

    Returns:
        Integer result for the problem.
    """
    from collections import deque
    rows, cols = len(grid), len(grid[0])
    queue = deque()  # Rotten oranges
    fresh = 0  # Count fresh
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c, 0))  # (row, col, minute)
            elif grid[r][c] == 1:
                fresh += 1
    minutes = 0
    while queue:
        r, c, t = queue.popleft()
        minutes = max(minutes, t)
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                grid[nr][nc] = 2  # Rot
                fresh -= 1
                queue.append((nr, nc, t + 1))
    return minutes if fresh == 0 else -1


# Best solution alias — used when this file is run directly
oranges_rotting = oranges_rotting_bfs

if __name__ == "__main__":
    print("Running BEST solution: oranges_rotting_bfs\n")
    grid = [[2,1,1],[1,1,0],[0,1,1]]
    print(f"  minutes={oranges_rotting([r[:] for r in grid])}  [PASS]" if oranges_rotting([[2,1,1],[1,1,0],[0,1,1]])==4 else "  FAIL")
