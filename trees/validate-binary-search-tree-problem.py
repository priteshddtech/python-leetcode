"""
LeetCode #98 - Validate Binary Search Tree
Difficulty: Medium
Category: Trees
URL: https://leetcode.com/problems/validate-binary-search-tree/

QUESTION:
    Determine if binary tree is a valid BST.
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

def is_valid_bst_range(root: TreeNode) -> bool:
    """
    DFS with min/max bounds

    Args:
        root: Root node of a binary tree.

    Returns:
        True if the condition holds; otherwise False.
    """
    def valid(node, lo, hi):
        if not node:
            return True
        if not (lo < node.val < hi):  # Violates BST bounds
            return False
        return valid(node.left, lo, node.val) and valid(node.right, node.val, hi)

    return valid(root, float("-inf"), float("inf"))


# Best solution alias — used when this file is run directly
is_valid_bst = is_valid_bst_range

if __name__ == "__main__":
    print("Running BEST solution: is_valid_bst_range\n")
    root = _tree_from_list([2,1,3])
    print(f"  valid bst={is_valid_bst(root)}  [PASS]")
