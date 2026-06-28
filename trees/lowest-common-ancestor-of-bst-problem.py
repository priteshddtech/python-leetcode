"""
LeetCode #235 - Lowest Common Ancestor of a BST
Difficulty: Medium
Category: Trees
URL: https://leetcode.com/problems/lowest-common-ancestor-of-a-binary-search-tree/

QUESTION:
    Find LCA of two nodes in a BST.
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

def lowest_common_ancestor_bst(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    """
    BST property walk

    Complexity: O(h)

    Args:
        root: Root node of a binary tree.
        p: First tree node reference.
        q: Second tree node reference.

    Returns:
        Root node of the resulting binary tree.
    """
    while root:  # Descend from root
        if p.val < root.val and q.val < root.val:  # Both left
            root = root.left
        elif p.val > root.val and q.val > root.val:  # Both right
            root = root.right
        else:  # Split between subtrees
            return root
    return root


# Best solution alias — used when this file is run directly
lowest_common_ancestor = lowest_common_ancestor_bst

if __name__ == "__main__":
    print("Running BEST solution: lowest_common_ancestor_bst\n")
    root = _tree_from_list([6,2,8,0,4,7,9,None,None,3,5])
    p = root.left; q = root.right
    lca = lowest_common_ancestor(root, p, q)
    print(f"  lca={lca.val}  [{'PASS' if lca.val == 6 else 'FAIL'}]")
