"""
LeetCode #230 - Kth Smallest Element in a BST
Difficulty: Medium
Category: Trees
URL: https://leetcode.com/problems/kth-smallest-element-in-a-bst/

QUESTION:
    Return kth smallest value in BST (1-indexed).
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

def kth_smallest_inorder(root: TreeNode, k: int) -> int:
    """
    Inorder traversal

    Complexity: O(h+k)

    Args:
        root: Root node of a binary tree.
        k: Count or kth-element index.

    Returns:
        Integer result for the problem.
    """
    stack = []  # Simulated recursion stack
    cur = root
    while True:
        while cur:  # Go left as far as possible
            stack.append(cur)
            cur = cur.left
        cur = stack.pop()  # Process node
        k -= 1
        if k == 0:  # kth smallest found
            return cur.val
        cur = cur.right  # Go right


# Best solution alias — used when this file is run directly
kth_smallest = kth_smallest_inorder

if __name__ == "__main__":
    print("Running BEST solution: kth_smallest_inorder\n")
    root = _tree_from_list([3,1,4,None,2])
    print(f"  kth=1 -> {kth_smallest(root,1)}  [PASS]" if kth_smallest(root,1)==1 else "  FAIL")
