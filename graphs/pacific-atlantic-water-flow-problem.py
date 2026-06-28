"""
LeetCode #417 - Pacific Atlantic Water Flow
Difficulty: Medium
Category: Graphs
URL: https://leetcode.com/problems/pacific-atlantic-water-flow/

QUESTION:
    Cells that can flow to both Pacific and Atlantic oceans.
"""

def pacific_atlantic_dfs(heights: list[list[int]]) -> list[list[int]]:
    """
    Reverse DFS from both oceans

    Args:
        heights: List of histogram bar heights.

    Returns:
        List of integer lists (combinations, intervals, etc.).
    """
    if not heights:
        return []
    rows, cols = len(heights), len(heights[0])
    pac, atl = set(), set()  # Reachable from each ocean

    def dfs(r, c, visited):
        visited.add((r, c))
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
                if heights[nr][nc] >= heights[r][c]:  # Can flow uphill in reverse
                    dfs(nr, nc, visited)

    for c in range(cols):  # Pacific top row + Atlantic bottom row
        dfs(0, c, pac); dfs(rows-1, c, atl)
    for r in range(rows):  # Pacific left col + Atlantic right col
        dfs(r, 0, pac); dfs(r, cols-1, atl)
    return [[r, c] for r, c in pac & atl]  # Intersection


# Best solution alias — used when this file is run directly
pacific_atlantic = pacific_atlantic_dfs

if __name__ == "__main__":
    print("Running BEST solution: pacific_atlantic_dfs\n")
    heights = [[1,2,2,3,5],[3,2,3,4,4],[2,4,5,3,1],[6,7,1,4,5],[5,1,1,2,4]]
    result = pacific_atlantic(heights)
    print(f"  cells={len(result)}  [PASS]" if len(result)==7 else "  FAIL")
