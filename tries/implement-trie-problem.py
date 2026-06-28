"""
LeetCode #208 - Implement Trie (Prefix Tree)
Difficulty: Medium
Category: Tries
URL: https://leetcode.com/problems/implement-trie-prefix-tree/

QUESTION:
    Implement a trie with insert, search, and startsWith.
"""

class Trie:
    """
    Nested dict nodes

    LeetCode design/data-structure implementation.
    """

    def __init__(self):
        """
        Initialize a new `Trie` instance.

        Returns:
            None.
        """
        self.root = {}  # Empty root map

    def insert(self, word: str) -> None:
        """
        Solve 'Implement Trie (Prefix Tree)' using the insert approach.

        Args:
            word: Input word or string token.


        Note:
            Method of `Trie`.
        """
        node = self.root  # Start at root
        for c in word:  # Each character
            node = node.setdefault(c, {})  # Create child if missing
        node["#"] = True  # End-of-word marker

    def search(self, word: str) -> bool:
        """
        Solve 'Implement Trie (Prefix Tree)' using the search approach.

        Args:
            word: Input word or string token.

        Returns:
            True if the condition holds; otherwise False.

        Note:
            Method of `Trie`.
        """
        node = self.root
        for c in word:
            if c not in node:
                return False
            node = node[c]
        return "#" in node  # Must be complete word

    def startsWith(self, prefix: str) -> bool:
        """
        Solve 'Implement Trie (Prefix Tree)' using the startsWith approach.

        Args:
            prefix: Prefix (str).

        Returns:
            True if the condition holds; otherwise False.

        Note:
            Method of `Trie`.
        """
        node = self.root
        for c in prefix:
            if c not in node:
                return False
            node = node[c]
        return True  # Prefix path exists


# Best solution alias — used when this file is run directly
Trie = Trie

if __name__ == "__main__":
    print("Running BEST solution: Trie\n")
    t = Trie()
    t.insert("apple")
    print(f"  search apple={t.search('apple')}  [PASS]" if t.search("apple") else "  FAIL")
    print(f"  startsWith app={t.startsWith('app')}  [PASS]" if t.startsWith("app") else "  FAIL")
