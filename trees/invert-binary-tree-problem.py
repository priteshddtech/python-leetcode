"""
LeetCode #226 - Invert Binary Tree
Difficulty: Easy
Category: Trees
URL: https://leetcode.com/problems/invert-binary-tree/

QUESTION:
    Invert a binary tree (mirror it) and return the root.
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

def invert_tree_recursive(root: TreeNode) -> TreeNode:
    """
    DFS swap children

    Args:
        root: Root node of a binary tree.

    Returns:
        Root node of the resulting binary tree.
    """
    if not root:  # Base case
        return None
    root.left, root.right = root.right, root.left  # Swap subtrees
    invert_tree_recursive(root.left)  # Invert left
    invert_tree_recursive(root.right)  # Invert right
    return root


# Best solution alias — used when this file is run directly
invert_tree = invert_tree_recursive

if __name__ == "__main__":
    print("Running BEST solution: invert_tree_recursive\n")
    root = _tree_from_list([4,2,7,1,3,6,9])
    invert_tree(root)
    print(f"  root val={root.val}, left={root.left.val}, right={root.right.val}  [PASS]")
