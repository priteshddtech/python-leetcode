"""
LeetCode #211 - Design Add and Search Words Data Structure
Difficulty: Medium
Category: Tries
URL: https://leetcode.com/problems/design-add-and-search-words-data-structure/

QUESTION:
    Support addWord and search with '.' wildcard matching any letter.
"""

class WordDictionary:
    """
    Trie + DFS for wildcards

    LeetCode design/data-structure implementation.
    """

    def __init__(self):
        """
        Initialize a new `WordDictionary` instance.

        Returns:
            None.
        """
        self.root = {}  # Trie root

    def addWord(self, word: str) -> None:
        """
        Solve 'Design Add and Search Words Data Structure' using the addWord approach.

        Args:
            word: Input word or string token.


        Note:
            Method of `WordDictionary`.
        """
        node = self.root
        for c in word:
            node = node.setdefault(c, {})
        node["#"] = True

    def search(self, word: str) -> bool:
        """
        Solve 'Design Add and Search Words Data Structure' using the search approach.

        Args:
            word: Input word or string token.

        Returns:
            True if the condition holds; otherwise False.

        Note:
            Method of `WordDictionary`.
        """
        def dfs(node, i):
            if i == len(word):
                return "#" in node
            c = word[i]
            if c == ".":  # Wildcard — try all children
                return any(dfs(child, i + 1) for k, child in node.items() if k != "#")
            if c not in node:
                return False
            return dfs(node[c], i + 1)

        return dfs(self.root, 0)


# Best solution alias — used when this file is run directly
WordDictionary = WordDictionary

if __name__ == "__main__":
    print("Running BEST solution: WordDictionary\n")
    wd = WordDictionary()
    wd.addWord("bad"); wd.addWord("dad"); wd.addWord("mad")
    print(f"  search .ad={wd.search('.ad')}  [PASS]" if wd.search(".ad") else "  FAIL")
