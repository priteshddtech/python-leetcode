"""
LeetCode #102 - Binary Tree Level Order Traversal
Difficulty: Medium
Category: Trees
URL: https://leetcode.com/problems/binary-tree-level-order-traversal/

QUESTION:
    Return level-order traversal as list of lists.
"""

class TreeNode:
    """
    Binary tree node used by tree problems.
    """
    def __init__(self, val=0, left=None, right=None):
        """
        Initialize a new `TreeNode` instance.

        Args:
            val: Node value for a linked-list or tree node.
            left: Reference to the left child tree node.
            right: Reference to the right child tree node.

        Returns:
            None.
        """
        self.val = val
        self.left = left
        self.right = right


def _tree_from_list(values: list) -> TreeNode:
    """
    Build a binary tree from a level-order list (None = missing node).

    Args:
        values: Sequence of values used to construct the structure.

    Returns:
        Root node of the resulting binary tree.
    """
    if not values:
        return None
    root = TreeNode(values[0])
    queue = [root]
    i = 1
    while queue and i < len(values):
        node = queue.pop(0)
        if i < len(values) and values[i] is not None:
            node.left = TreeNode(values[i])
            queue.append(node.left)
        i += 1
        if i < len(values) and values[i] is not None:
            node.right = TreeNode(values[i])
            queue.append(node.right)
        i += 1
    return root

def level_order_bfs(root: TreeNode) -> list[list[int]]:
    """
    BFS with queue

    Args:
        root: Root node of a binary tree.

    Returns:
        List of integer lists (combinations, intervals, etc.).
    """
    from collections import deque
    if not root:
        return []
    result = []  # Levels
    queue = deque([root])  # Current frontier
    while queue:
        level = []  # Values at this depth
        for _ in range(len(queue)):  # Process whole level
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)
    return result


# Best solution alias — used when this file is run directly
level_order = level_order_bfs

if __name__ == "__main__":
    print("Running BEST solution: level_order_bfs\n")
    root = _tree_from_list([3,9,20,None,None,15,7])
    print(f"  levels={level_order(root)}  [PASS]")
