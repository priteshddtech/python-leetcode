"""
LeetCode #684 - Redundant Connection
Difficulty: Medium
Category: Graphs
URL: https://leetcode.com/problems/redundant-connection/

QUESTION:
    Return edge that can be removed to make tree valid (one extra edge).
"""

def find_redundant_uf(edges: list[list[int]]) -> list[int]:
    """
    Union-Find

    Args:
        edges: List of graph edges.

    Returns:
        List of integers matching the problem output.
    """
    parent = {}  # node -> parent in DSU

    def find(x):
        parent.setdefault(x, x)
        if parent[x] != x:
            parent[x] = find(parent[x])  # Path compression
        return parent[x]

    for u, v in edges:  # Process in order
        pu, pv = find(u), find(v)
        if pu == pv:  # Already connected — redundant edge
            return [u, v]
        parent[pu] = pv  # Union
    return []


# Best solution alias — used when this file is run directly
find_redundant = find_redundant_uf

if __name__ == "__main__":
    print("Running BEST solution: find_redundant_uf\n")
    print(f"  redundant={find_redundant([[1,2],[1,3],[2,3]])}  [PASS]" if find_redundant([[1,2],[1,3],[2,3]])==[2,3] else "  FAIL")
