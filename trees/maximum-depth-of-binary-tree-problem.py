"""
LeetCode #104 - Maximum Depth of Binary Tree
Difficulty: Easy
Category: Trees
URL: https://leetcode.com/problems/maximum-depth-of-binary-tree/

QUESTION:
    Return the maximum depth of a binary tree.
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

def max_depth_recursive(root: TreeNode) -> int:
    """
    Recursive 1 + max(children)

    Args:
        root: Root node of a binary tree.

    Returns:
        Integer result for the problem.
    """
    if not root:
        return 0
    return 1 + max(max_depth_recursive(root.left), max_depth_recursive(root.right))


# Best solution alias — used when this file is run directly
max_depth = max_depth_recursive

if __name__ == "__main__":
    print("Running BEST solution: max_depth_recursive\n")
    root = _tree_from_list([3,9,20,None,None,15,7])
    print(f"  depth={max_depth(root)}  [{'PASS' if max_depth(root) == 3 else 'FAIL'}]")
