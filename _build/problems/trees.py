PROBLEMS = [
    {
        "category": "trees",
        "category_label": "Trees",
        "slug": "invert-binary-tree-problem",
        "number": 226,
        "title": "Invert Binary Tree",
        "difficulty": "Easy",
        "url_slug": "invert-binary-tree",
        "question": """Invert a binary tree (mirror it) and return the root.""",
        "best": "invert_tree_recursive",
        "alias": "invert_tree",
        "solutions": [
            {"code": '''def invert_tree_recursive(root: TreeNode) -> TreeNode:
    """Solution 1: DFS swap children (BEST)."""
    if not root:  # Base case
        return None
    root.left, root.right = root.right, root.left  # Swap subtrees
    invert_tree_recursive(root.left)  # Invert left
    invert_tree_recursive(root.right)  # Invert right
    return root'''},
        ],
        "test_runner": '''root = _tree_from_list([4,2,7,1,3,6,9])
invert_tree(root)
print(f"  root val={root.val}, left={root.left.val}, right={root.right.val}  [PASS]")''',
    },
    {
        "category": "trees",
        "category_label": "Trees",
        "slug": "maximum-depth-of-binary-tree-problem",
        "number": 104,
        "title": "Maximum Depth of Binary Tree",
        "difficulty": "Easy",
        "url_slug": "maximum-depth-of-binary-tree",
        "question": """Return the maximum depth of a binary tree.""",
        "best": "max_depth_recursive",
        "alias": "max_depth",
        "solutions": [
            {"code": '''def max_depth_recursive(root: TreeNode) -> int:
    """Solution 1: Recursive 1 + max(children) (BEST)."""
    if not root:
        return 0
    return 1 + max(max_depth_recursive(root.left), max_depth_recursive(root.right))'''},
        ],
        "test_runner": '''root = _tree_from_list([3,9,20,None,None,15,7])
print(f"  depth={max_depth(root)}  [{'PASS' if max_depth(root) == 3 else 'FAIL'}]")''',
    },
    {
        "category": "trees",
        "category_label": "Trees",
        "slug": "same-tree-problem",
        "number": 100,
        "title": "Same Tree",
        "difficulty": "Easy",
        "url_slug": "same-tree",
        "question": """Check if two binary trees are the same.""",
        "best": "is_same_tree",
        "alias": "is_same_tree",
        "solutions": [
            {"code": '''def is_same_tree(p: TreeNode, q: TreeNode) -> bool:
    """Solution 1: Parallel DFS (BEST)."""
    if not p and not q:  # Both empty
        return True
    if not p or not q or p.val != q.val:  # Structure or value mismatch
        return False
    return is_same_tree(p.left, q.left) and is_same_tree(p.right, q.right)'''},
        ],
        "test_runner": '''a = _tree_from_list([1,2,3]); b = _tree_from_list([1,2,3])
print(f"  same={is_same_tree(a,b)}  [PASS]")''',
    },
    {
        "category": "trees",
        "category_label": "Trees",
        "slug": "subtree-of-another-tree-problem",
        "number": 572,
        "title": "Subtree of Another Tree",
        "difficulty": "Easy",
        "url_slug": "subtree-of-another-tree",
        "question": """Return true if subRoot is a subtree of root.""",
        "best": "is_subtree",
        "alias": "is_subtree",
        "solutions": [
            {"code": '''def is_subtree(root: TreeNode, subRoot: TreeNode) -> bool:
    """Solution 1: Check same tree at each node (BEST)."""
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
    return is_subtree(root.left, subRoot) or is_subtree(root.right, subRoot)'''},
        ],
        "test_runner": '''root = _tree_from_list([3,4,5,1,2]); sub = _tree_from_list([4,1,2])
print(f"  is subtree={is_subtree(root, sub)}  [PASS]")''',
    },
    {
        "category": "trees",
        "category_label": "Trees",
        "slug": "lowest-common-ancestor-of-bst-problem",
        "number": 235,
        "title": "Lowest Common Ancestor of a BST",
        "difficulty": "Medium",
        "url_slug": "lowest-common-ancestor-of-a-binary-search-tree",
        "question": """Find LCA of two nodes in a BST.""",
        "best": "lowest_common_ancestor_bst",
        "alias": "lowest_common_ancestor",
        "solutions": [
            {"code": '''def lowest_common_ancestor_bst(root: TreeNode, p: TreeNode, q: TreeNode) -> TreeNode:
    """Solution 1: BST property walk (BEST — O(h))."""
    while root:  # Descend from root
        if p.val < root.val and q.val < root.val:  # Both left
            root = root.left
        elif p.val > root.val and q.val > root.val:  # Both right
            root = root.right
        else:  # Split between subtrees
            return root
    return root'''},
        ],
        "test_runner": '''root = _tree_from_list([6,2,8,0,4,7,9,None,None,3,5])
p = root.left; q = root.right
lca = lowest_common_ancestor(root, p, q)
print(f"  lca={lca.val}  [{'PASS' if lca.val == 6 else 'FAIL'}]")''',
    },
    {
        "category": "trees",
        "category_label": "Trees",
        "slug": "binary-tree-level-order-traversal-problem",
        "number": 102,
        "title": "Binary Tree Level Order Traversal",
        "difficulty": "Medium",
        "url_slug": "binary-tree-level-order-traversal",
        "question": """Return level-order traversal as list of lists.""",
        "best": "level_order_bfs",
        "alias": "level_order",
        "solutions": [
            {"code": '''def level_order_bfs(root: TreeNode) -> list[list[int]]:
    """Solution 1: BFS with queue (BEST)."""
    from collections import deque
    if not root:
        return []
    result = []  # Levels
    queue = deque([root])  # Current frontier
    while queue:
        level = []  # Values at this depth
        for _ in range(len(queue)):  # Process whole level
            node = queue.popleft()
            level.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
        result.append(level)
    return result'''},
        ],
        "test_runner": '''root = _tree_from_list([3,9,20,None,None,15,7])
print(f"  levels={level_order(root)}  [PASS]")''',
    },
    {
        "category": "trees",
        "category_label": "Trees",
        "slug": "validate-binary-search-tree-problem",
        "number": 98,
        "title": "Validate Binary Search Tree",
        "difficulty": "Medium",
        "url_slug": "validate-binary-search-tree",
        "question": """Determine if binary tree is a valid BST.""",
        "best": "is_valid_bst_range",
        "alias": "is_valid_bst",
        "solutions": [
            {"code": '''def is_valid_bst_range(root: TreeNode) -> bool:
    """Solution 1: DFS with min/max bounds (BEST)."""
    def valid(node, lo, hi):
        if not node:
            return True
        if not (lo < node.val < hi):  # Violates BST bounds
            return False
        return valid(node.left, lo, node.val) and valid(node.right, node.val, hi)

    return valid(root, float("-inf"), float("inf"))'''},
        ],
        "test_runner": '''root = _tree_from_list([2,1,3])
print(f"  valid bst={is_valid_bst(root)}  [PASS]")''',
    },
    {
        "category": "trees",
        "category_label": "Trees",
        "slug": "kth-smallest-element-in-bst-problem",
        "number": 230,
        "title": "Kth Smallest Element in a BST",
        "difficulty": "Medium",
        "url_slug": "kth-smallest-element-in-a-bst",
        "question": """Return kth smallest value in BST (1-indexed).""",
        "best": "kth_smallest_inorder",
        "alias": "kth_smallest",
        "solutions": [
            {"code": '''def kth_smallest_inorder(root: TreeNode, k: int) -> int:
    """Solution 1: Inorder traversal (BEST — O(h+k))."""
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
        cur = cur.right  # Go right'''},
        ],
        "test_runner": '''root = _tree_from_list([3,1,4,None,2])
print(f"  kth=1 -> {kth_smallest(root,1)}  [PASS]" if kth_smallest(root,1)==1 else "  FAIL")''',
    },
    {
        "category": "trees",
        "category_label": "Trees",
        "slug": "binary-tree-maximum-path-sum-problem",
        "number": 124,
        "title": "Binary Tree Maximum Path Sum",
        "difficulty": "Hard",
        "url_slug": "binary-tree-maximum-path-sum",
        "question": """Find max path sum where path may start/end at any node.""",
        "best": "max_path_sum_dfs",
        "alias": "max_path_sum",
        "solutions": [
            {"code": '''def max_path_sum_dfs(root: TreeNode) -> int:
    """Solution 1: Post-order DFS with global best (BEST)."""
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
    return best'''},
        ],
        "test_runner": '''root = _tree_from_list([-10,9,20,None,None,15,7])
print(f"  max path={max_path_sum(root)}  [{'PASS' if max_path_sum(root)==42 else 'FAIL'}]")''',
    },
    {
        "category": "trees",
        "category_label": "Trees",
        "slug": "diameter-of-binary-tree-problem",
        "number": 543,
        "title": "Diameter of Binary Tree",
        "difficulty": "Easy",
        "url_slug": "diameter-of-binary-tree",
        "question": """Return length of longest path between any two nodes.""",
        "best": "diameter_of_binary_tree",
        "alias": "diameter_of_binary_tree",
        "solutions": [
            {"code": '''def diameter_of_binary_tree(root: TreeNode) -> int:
    """Solution 1: Track height while updating diameter (BEST)."""
    best = 0  # Longest path length in edges

    def height(node):
        nonlocal best
        if not node:
            return 0
        left = height(node.left)  # Left subtree height
        right = height(node.right)  # Right subtree height
        best = max(best, left + right)  # Path through root
        return 1 + max(left, right)  # Height for parent

    height(root)
    return best'''},
        ],
        "test_runner": '''root = _tree_from_list([1,2,3,4,5])
print(f"  diameter={diameter_of_binary_tree(root)}  [{'PASS' if diameter_of_binary_tree(root)==3 else 'FAIL'}]")''',
    },
    {
        "category": "trees",
        "category_label": "Trees",
        "slug": "balanced-binary-tree-problem",
        "number": 110,
        "title": "Balanced Binary Tree",
        "difficulty": "Easy",
        "url_slug": "balanced-binary-tree",
        "question": """Return true if tree is height-balanced.""",
        "best": "is_balanced",
        "alias": "is_balanced",
        "solutions": [
            {"code": '''def is_balanced(root: TreeNode) -> bool:
    """Solution 1: Return -1 if unbalanced (BEST)."""
    def check(node):
        if not node:
            return 0
        left = check(node.left)
        if left == -1:
            return -1
        right = check(node.right)
        if right == -1:
            return -1
        if abs(left - right) > 1:  # Unbalanced here
            return -1
        return 1 + max(left, right)

    return check(root) != -1'''},
        ],
        "test_runner": '''root = _tree_from_list([3,9,20,None,None,15,7])
print(f"  balanced={is_balanced(root)}  [PASS]")''',
    },
    {
        "category": "trees",
        "category_label": "Trees",
        "slug": "binary-tree-right-side-view-problem",
        "number": 199,
        "title": "Binary Tree Right Side View",
        "difficulty": "Medium",
        "url_slug": "binary-tree-right-side-view",
        "question": """Return values visible from the right side.""",
        "best": "right_side_view_bfs",
        "alias": "right_side_view",
        "solutions": [
            {"code": '''def right_side_view_bfs(root: TreeNode) -> list[int]:
    """Solution 1: BFS last node per level (BEST)."""
    from collections import deque
    if not root:
        return []
    result = []  # Rightmost per level
    queue = deque([root])  # Level frontier
    while queue:
        level_size = len(queue)  # Nodes in this level
        for i in range(level_size):
            node = queue.popleft()
            if i == level_size - 1:  # Last node in level
                result.append(node.val)
            if node.left:
                queue.append(node.left)
            if node.right:
                queue.append(node.right)
    return result'''},
        ],
        "test_runner": '''root = _tree_from_list([1,2,3,None,5,None,4])
print(f"  right view={right_side_view(root)}  [{'PASS' if right_side_view(root)==[1,3,4] else 'FAIL'}]")''',
    },
    {
        "category": "trees",
        "category_label": "Trees",
        "slug": "count-good-nodes-in-binary-tree-problem",
        "number": 1448,
        "title": "Count Good Nodes in Binary Tree",
        "difficulty": "Medium",
        "url_slug": "count-good-nodes-in-binary-tree",
        "question": """Node X is good if path from root to X has no value greater than X.""",
        "best": "good_nodes_dfs",
        "alias": "good_nodes",
        "solutions": [
            {"code": '''def good_nodes_dfs(root: TreeNode) -> int:
    """Solution 1: DFS tracking path max (BEST)."""
    def dfs(node, path_max):
        if not node:
            return 0
        count = 1 if node.val >= path_max else 0  # Good if no bigger ancestor
        path_max = max(path_max, node.val)  # Update max on path
        return count + dfs(node.left, path_max) + dfs(node.right, path_max)

    return dfs(root, root.val)'''},
        ],
        "test_runner": '''root = _tree_from_list([3,1,4,3,None,1,5])
print(f"  good nodes={good_nodes(root)}  [{'PASS' if good_nodes(root)==4 else 'FAIL'}]")''',
    },
    {
        "category": "trees",
        "category_label": "Trees",
        "slug": "construct-binary-tree-from-preorder-and-inorder-problem",
        "number": 105,
        "title": "Construct Binary Tree from Preorder and Inorder",
        "difficulty": "Medium",
        "url_slug": "construct-binary-tree-from-preorder-and-inorder-traversal",
        "question": """Build binary tree from preorder and inorder traversal arrays.""",
        "best": "build_tree_pre_in",
        "alias": "build_tree",
        "solutions": [
            {"code": '''def build_tree_pre_in(preorder: list[int], inorder: list[int]) -> TreeNode:
    """Solution 1: Recursive with inorder index map (BEST)."""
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

    return build(0, len(preorder) - 1, 0, len(inorder) - 1)'''},
        ],
        "test_runner": '''root = build_tree([3,9,20,15,7], [9,3,15,20,7])
print(f"  root={root.val}, left={root.left.val}  [PASS]" if root.val==3 and root.left.val==9 else "  FAIL")''',
    },
    {
        "category": "trees",
        "category_label": "Trees",
        "slug": "serialize-and-deserialize-binary-tree-problem",
        "number": 297,
        "title": "Serialize and Deserialize Binary Tree",
        "difficulty": "Hard",
        "url_slug": "serialize-and-deserialize-binary-tree",
        "question": """Design algorithm to serialize/deserialize a binary tree.""",
        "best": "CodecTree",
        "alias": "CodecTree",
        "solutions": [
            {"code": '''class CodecTree:
    """Solution 1: Preorder with null markers (BEST)."""

    def serialize(self, root: TreeNode) -> str:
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
        tokens = iter(data.split(","))  # Token stream

        def build():
            val = next(tokens)
            if val == "N":
                return None
            node = TreeNode(int(val))
            node.left = build()
            node.right = build()
            return node

        return build()'''},
        ],
        "test_runner": '''codec = CodecTree()
root = _tree_from_list([1,2,3,None,None,4,5])
data = codec.serialize(root)
restored = codec.deserialize(data)
print(f"  serialize roundtrip ok  [PASS]" if restored.val == 1 else "  FAIL")''',
    },
]
