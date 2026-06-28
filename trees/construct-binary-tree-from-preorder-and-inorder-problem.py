"""
LeetCode #105 - Construct Binary Tree from Preorder and Inorder
Difficulty: Medium
Category: Trees
URL: https://leetcode.com/problems/construct-binary-tree-from-preorder-and-inorder-traversal/

QUESTION:
    Build binary tree from preorder and inorder traversal arrays.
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

def build_tree_pre_in(preorder: list[int], inorder: list[int]) -> TreeNode:
    """
    Recursive with inorder index map

    Args:
        preorder: Preorder traversal of a binary tree.
        inorder: Inorder traversal of a binary tree.

    Returns:
        Root node of the resulting binary tree.
    """
    index = {val: i for i, val in enumerate(inorder)}  # val -> inorder index

    def build(pre_lo, pre_hi, in_lo, in_hi):
        if pre_lo > pre_hi:
            return None
        root_val = preorder[pre_lo]  # Root is first in preorder
        root = TreeNode(root_val)
        mid = index[root_val]  # Root position in inorder
        left_size = mid - in_lo  # Left subtree size
        root.left = build(pre_lo + 1, pre_lo + left_size, in_lo, mid - 1)
        root.right = build(pre_lo + left_size + 1, pre_hi, mid + 1, in_hi)
        return root

    return build(0, len(preorder) - 1, 0, len(inorder) - 1)


# Best solution alias — used when this file is run directly
build_tree = build_tree_pre_in

if __name__ == "__main__":
    print("Running BEST solution: build_tree_pre_in\n")
    root = build_tree([3,9,20,15,7], [9,3,15,20,7])
    print(f"  root={root.val}, left={root.left.val}  [PASS]" if root.val==3 and root.left.val==9 else "  FAIL")
