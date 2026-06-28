"""
LeetCode #199 - Binary Tree Right Side View
Difficulty: Medium
Category: Trees
URL: https://leetcode.com/problems/binary-tree-right-side-view/

QUESTION:
    Return values visible from the right side.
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

def right_side_view_bfs(root: TreeNode) -> list[int]:
    """
    BFS last node per level

    Args:
        root: Root node of a binary tree.

    Returns:
        List of integers matching the problem output.
    """
    from collections import deque
    if not root:
        return []
    result = []  # Rightmost per level
    queue = deque([root])  # Level frontier
    while queue:
        level_size = len(queue)  # Nodes in this level
        for i in range(level_size):
            node = queue.popleft()
            if i == level_size - 1:  # Last node in level
                result.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    return result


# Best solution alias — used when this file is run directly
right_side_view = right_side_view_bfs

if __name__ == "__main__":
    print("Running BEST solution: right_side_view_bfs\n")
    root = _tree_from_list([1,2,3,None,5,None,4])
    print(f"  right view={right_side_view(root)}  [{'PASS' if right_side_view(root)==[1,3,4] else 'FAIL'}]")
