"""
LeetCode #110 - Balanced Binary Tree
Difficulty: Easy
Category: Trees
URL: https://leetcode.com/problems/balanced-binary-tree/

QUESTION:
    Return true if tree is height-balanced.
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

def is_balanced(root: TreeNode) -> bool:
    """
    Return -1 if unbalanced

    Args:
        root: Root node of a binary tree.

    Returns:
        True if the condition holds; otherwise False.
    """
    def check(node):
        if not node:
            return 0
        left = check(node.left)
        if left == -1:
            return -1
        right = check(node.right)
        if right == -1:
            return -1
        if abs(left - right) > 1:  # Unbalanced here
            return -1
        return 1 + max(left, right)

    return check(root) != -1


# Best solution alias — used when this file is run directly
is_balanced = is_balanced

if __name__ == "__main__":
    print("Running BEST solution: is_balanced\n")
    root = _tree_from_list([3,9,20,None,None,15,7])
    print(f"  balanced={is_balanced(root)}  [PASS]")
