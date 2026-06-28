"""
LeetCode #212 - Word Search II
Difficulty: Hard
Category: Tries
URL: https://leetcode.com/problems/word-search-ii/

QUESTION:
    Find all words from list that exist in board (can move to adjacent cells).
"""

def find_words_trie(board: list[list[str]], words: list[str]) -> list[str]:
    """
    Trie + backtracking on board

    Args:
        board: 2D board as a list of lists.
        words: List of words or strings.

    Returns:
        List of strings matching the problem output.
    """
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
    return list(result)


# Best solution alias — used when this file is run directly
find_words = find_words_trie

if __name__ == "__main__":
    print("Running BEST solution: find_words_trie\n")
    board = [["o","a","a","n"],["e","t","a","e"],["i","h","k","r"],["i","f","l","v"]]
    words = ["oath","pea","eat","rain"]
    found = set(find_words(board, words))
    print(f"  found={found}  [{'PASS' if 'eat' in found and 'oath' in found else 'FAIL'}]")
