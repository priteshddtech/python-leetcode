"""
LeetCode #1448 - Count Good Nodes in Binary Tree
Difficulty: Medium
Category: Trees
URL: https://leetcode.com/problems/count-good-nodes-in-binary-tree/

QUESTION:
    Node X is good if path from root to X has no value greater than X.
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

def good_nodes_dfs(root: TreeNode) -> int:
    """
    DFS tracking path max

    Args:
        root: Root node of a binary tree.

    Returns:
        Integer result for the problem.
    """
    def dfs(node, path_max):
        if not node:
            return 0
        count = 1 if node.val >= path_max else 0  # Good if no bigger ancestor
        path_max = max(path_max, node.val)  # Update max on path
        return count + dfs(node.left, path_max) + dfs(node.right, path_max)

    return dfs(root, root.val)


# Best solution alias — used when this file is run directly
good_nodes = good_nodes_dfs

if __name__ == "__main__":
    print("Running BEST solution: good_nodes_dfs\n")
    root = _tree_from_list([3,1,4,3,None,1,5])
    print(f"  good nodes={good_nodes(root)}  [{'PASS' if good_nodes(root)==4 else 'FAIL'}]")
