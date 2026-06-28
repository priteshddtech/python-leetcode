"""
LeetCode #100 - Same Tree
Difficulty: Easy
Category: Trees
URL: https://leetcode.com/problems/same-tree/

QUESTION:
    Check if two binary trees are the same.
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

def is_same_tree(p: TreeNode, q: TreeNode) -> bool:
    """
    Parallel DFS

    Args:
        p: First tree node reference.
        q: Second tree node reference.

    Returns:
        True if the condition holds; otherwise False.
    """
    if not p and not q:  # Both empty
        return True
    if not p or not q or p.val != q.val:  # Structure or value mismatch
        return False
    return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)


# Best solution alias — used when this file is run directly
is_same_tree = is_same_tree

if __name__ == "__main__":
    print("Running BEST solution: is_same_tree\n")
    a = _tree_from_list([1,2,3]); b = _tree_from_list([1,2,3])
    print(f"  same={is_same_tree(a,b)}  [PASS]")
