PROBLEMS = [
    {
        "category": "tries",
        "category_label": "Tries",
        "slug": "implement-trie-problem",
        "number": 208,
        "title": "Implement Trie (Prefix Tree)",
        "difficulty": "Medium",
        "url_slug": "implement-trie-prefix-tree",
        "question": """Implement a trie with insert, search, and startsWith.""",
        "best": "Trie",
        "alias": "Trie",
        "solutions": [
            {"code": '''class Trie:
    """Solution 1: Nested dict nodes (BEST)."""

    def __init__(self):
        self.root = {}  # Empty root map

    def insert(self, word: str) -> None:
        node = self.root  # Start at root
        for c in word:  # Each character
            node = node.setdefault(c, {})  # Create child if missing
        node["#"] = True  # End-of-word marker

    def search(self, word: str) -> bool:
        node = self.root
        for c in word:
            if c not in node:
                return False
            node = node[c]
        return "#" in node  # Must be complete word

    def startsWith(self, prefix: str) -> bool:
        node = self.root
        for c in prefix:
            if c not in node:
                return False
            node = node[c]
        return True  # Prefix path exists'''},
        ],
        "test_runner": '''t = Trie()
t.insert("apple")
print(f"  search apple={t.search('apple')}  [PASS]" if t.search("apple") else "  FAIL")
print(f"  startsWith app={t.startsWith('app')}  [PASS]" if t.startsWith("app") else "  FAIL")''',
    },
    {
        "category": "tries",
        "category_label": "Tries",
        "slug": "design-add-and-search-words-data-structure-problem",
        "number": 211,
        "title": "Design Add and Search Words Data Structure",
        "difficulty": "Medium",
        "url_slug": "design-add-and-search-words-data-structure",
        "question": """Support addWord and search with '.' wildcard matching any letter.""",
        "best": "WordDictionary",
        "alias": "WordDictionary",
        "solutions": [
            {"code": '''class WordDictionary:
    """Solution 1: Trie + DFS for wildcards (BEST)."""

    def __init__(self):
        self.root = {}  # Trie root

    def addWord(self, word: str) -> None:
        node = self.root
        for c in word:
            node = node.setdefault(c, {})
        node["#"] = True

    def search(self, word: str) -> bool:
        def dfs(node, i):
            if i == len(word):
                return "#" in node
            c = word[i]
            if c == ".":  # Wildcard — try all children
                return any(dfs(child, i + 1) for k, child in node.items() if k != "#")
            if c not in node:
                return False
            return dfs(node[c], i + 1)

        return dfs(self.root, 0)'''},
        ],
        "test_runner": '''wd = WordDictionary()
wd.addWord("bad"); wd.addWord("dad"); wd.addWord("mad")
print(f"  search .ad={wd.search('.ad')}  [PASS]" if wd.search(".ad") else "  FAIL")''',
    },
    {
        "category": "tries",
        "category_label": "Tries",
        "slug": "word-search-ii-problem",
        "number": 212,
        "title": "Word Search II",
        "difficulty": "Hard",
        "url_slug": "word-search-ii",
        "question": """Find all words from list that exist in board (can move to adjacent cells).""",
        "best": "find_words_trie",
        "alias": "find_words",
        "solutions": [
            {"code": '''def find_words_trie(board: list[list[str]], words: list[str]) -> list[str]:
    """Solution 1: Trie + backtracking on board (BEST)."""
    root = {}
    for w in words:  # Build trie from dictionary
        node = root
        for c in w:
            node = node.setdefault(c, {})
        node["#"] = w  # Store full word at end

    rows, cols = len(board), len(board[0])
    result = set()  # Found words

    def dfs(r, c, node):
        char = board[r][c]
        if char not in node:
            return
        nxt = node[char]
        if "#" in nxt:  # Word completed
            result.add(nxt["#"])
        board[r][c] = "#"  # Mark visited
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and board[nr][nc] != "#":
                dfs(nr, nc, nxt)
        board[r][c] = char  # Restore cell

    for r in range(rows):
        for c in range(cols):
            dfs(r, c, root)
    return list(result)'''},
        ],
        "test_runner": '''board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]]
words = ["oath","pea","eat","rain"]
found = set(find_words(board, words))
print(f"  found={found}  [{'PASS' if 'eat' in found and 'oath' in found else 'FAIL'}]")''',
    },
]
