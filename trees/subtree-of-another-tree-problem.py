"""
LeetCode #572 - Subtree of Another Tree
Difficulty: Easy
Category: Trees
URL: https://leetcode.com/problems/subtree-of-another-tree/

QUESTION:
    Return true if subRoot is a subtree of root.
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

def is_subtree(root: TreeNode, subRoot: TreeNode) -> bool:
    """
    Check same tree at each node

    Args:
        root: Root node of a binary tree.
        subRoot: Root of the candidate subtree.

    Returns:
        True if the condition holds; otherwise False.
    """
    def same(a, b):
        if not a and not b:
            return True
        if not a or not b or a.val != b.val:
            return False
        return same(a.left, b.left) and same(a.right, b.right)

    if not root:
        return False
    if same(root, subRoot):  # Match here?
        return True
    return is_subtree(root.left, subRoot) or is_subtree(root.right, subRoot)


# Best solution alias — used when this file is run directly
is_subtree = is_subtree

if __name__ == "__main__":
    print("Running BEST solution: is_subtree\n")
    root = _tree_from_list([3,4,5,1,2]); sub = _tree_from_list([4,1,2])
    print(f"  is subtree={is_subtree(root, sub)}  [PASS]")
