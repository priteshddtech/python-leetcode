"""
LeetCode #124 - Binary Tree Maximum Path Sum
Difficulty: Hard
Category: Trees
URL: https://leetcode.com/problems/binary-tree-maximum-path-sum/

QUESTION:
    Find max path sum where path may start/end at any node.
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

def max_path_sum_dfs(root: TreeNode) -> int:
    """
    Post-order DFS with global best

    Args:
        root: Root node of a binary tree.

    Returns:
        Integer result for the problem.
    """
    best = float("-inf")  # Global maximum path sum

    def gain(node):
        nonlocal best
        if not node:
            return 0
        left = max(gain(node.left), 0)  # Best left arm (ignore negative)
        right = max(gain(node.right), 0)  # Best right arm
        best = max(best, node.val + left + right)  # Path through node
        return node.val + max(left, right)  # Best single-side path upward

    gain(root)
    return best


# Best solution alias — used when this file is run directly
max_path_sum = max_path_sum_dfs

if __name__ == "__main__":
    print("Running BEST solution: max_path_sum_dfs\n")
    root = _tree_from_list([-10,9,20,None,None,15,7])
    print(f"  max path={max_path_sum(root)}  [{'PASS' if max_path_sum(root)==42 else 'FAIL'}]")
