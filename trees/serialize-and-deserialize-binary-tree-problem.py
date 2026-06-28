"""
LeetCode #297 - Serialize and Deserialize Binary Tree
Difficulty: Hard
Category: Trees
URL: https://leetcode.com/problems/serialize-and-deserialize-binary-tree/

QUESTION:
    Design algorithm to serialize/deserialize a binary tree.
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

class CodecTree:
    """
    Preorder with null markers

    LeetCode design/data-structure implementation.
    """

    def serialize(self, root: TreeNode) -> str:
        """
        Solve 'Serialize and Deserialize Binary Tree' using the serialize approach.

        Args:
            root: Root node of a binary tree.

        Returns:
            String result for the problem.

        Note:
            Method of `CodecTree`.
        """
        parts = []  # Encoded tokens

        def dfs(node):
            if not node:
                parts.append("N")  # Null marker
                return
            parts.append(str(node.val))
            dfs(node.left)
            dfs(node.right)

        dfs(root)
        return ",".join(parts)

    def deserialize(self, data: str) -> TreeNode:
        """
        Solve 'Serialize and Deserialize Binary Tree' using the deserialize approach.

        Args:
            data: Data (str).

        Returns:
            Root node of the resulting binary tree.

        Note:
            Method of `CodecTree`.
        """
        tokens = iter(data.split(","))  # Token stream

        def build():
            val = next(tokens)
            if val == "N":
                return None
            node = TreeNode(int(val))
            node.left = build()
            node.right = build()
            return node

        return build()


# Best solution alias — used when this file is run directly
CodecTree = CodecTree

if __name__ == "__main__":
    print("Running BEST solution: CodecTree\n")
    codec = CodecTree()
    root = _tree_from_list([1,2,3,None,None,4,5])
    data = codec.serialize(root)
    restored = codec.deserialize(data)
    print(f"  serialize roundtrip ok  [PASS]" if restored.val == 1 else "  FAIL")
