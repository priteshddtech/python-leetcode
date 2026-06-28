"""
LeetCode #543 - Diameter of Binary Tree
Difficulty: Easy
Category: Trees
URL: https://leetcode.com/problems/diameter-of-binary-tree/

QUESTION:
    Return length of longest path between any two nodes.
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

def diameter_of_binary_tree(root: TreeNode) -> int:
    """
    Track height while updating diameter

    Args:
        root: Root node of a binary tree.

    Returns:
        Integer result for the problem.
    """
    best = 0  # Longest path length in edges

    def height(node):
        nonlocal best
        if not node:
            return 0
        left = height(node.left)  # Left subtree height
        right = height(node.right)  # Right subtree height
        best = max(best, left + right)  # Path through root
        return 1 + max(left, right)  # Height for parent

    height(root)
    return best


# Best solution alias — used when this file is run directly
diameter_of_binary_tree = diameter_of_binary_tree

if __name__ == "__main__":
    print("Running BEST solution: diameter_of_binary_tree\n")
    root = _tree_from_list([1,2,3,4,5])
    print(f"  diameter={diameter_of_binary_tree(root)}  [{'PASS' if diameter_of_binary_tree(root)==3 else 'FAIL'}]")
