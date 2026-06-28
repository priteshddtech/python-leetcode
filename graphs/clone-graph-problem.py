"""
LeetCode #133 - Clone Graph
Difficulty: Medium
Category: Graphs
URL: https://leetcode.com/problems/clone-graph/

QUESTION:
    Return a deep copy of an undirected graph.
"""

class GraphNode:
    """
    Graph node with a value and neighbor list.
    """
    def __init__(self, val=0, neighbors=None):
        """
        Initialize a new `GraphNode` instance.

        Args:
            val: Integer value to insert, store, or compare.
            neighbors: Neighbors.

        Returns:
            None.
        """
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


def clone_graph_dfs(node: GraphNode) -> GraphNode:
    """
    DFS with old→new map

    Args:
        node: Current tree or graph node.

    Returns:
        Root or cloned node of the graph.
    """
    if not node:
        return None
    clones = {}  # original -> copy

    def dfs(n):
        if n in clones:
            return clones[n]
        copy = GraphNode(n.val)  # Create copy node
        clones[n] = copy
        for nei in n.neighbors:  # Clone neighbors
            copy.neighbors.append(dfs(nei))
        return copy

    return dfs(node)


# Best solution alias — used when this file is run directly
clone_graph = clone_graph_dfs

if __name__ == "__main__":
    print("Running BEST solution: clone_graph_dfs\n")
    n1 = GraphNode(1); n2 = GraphNode(2)
    n1.neighbors = [n2]; n2.neighbors = [n1]
    copy = clone_graph(n1)
    print(f"  cloned val={copy.val}, neighbors={len(copy.neighbors)}  [PASS]" if copy.val==1 and copy.neighbors[0].val==2 else "  FAIL")
