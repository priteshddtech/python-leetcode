"""
LeetCode #127 - Word Ladder
Difficulty: Hard
Category: Graphs
URL: https://leetcode.com/problems/word-ladder/

QUESTION:
    Shortest transformation sequence from beginWord to endWord using wordList.
"""

def ladder_length_bfs(beginWord: str, endWord: str, wordList: list[str]) -> int:
    """
    BFS shortest path

    Args:
        beginWord: Starting word for transformation.
        endWord: Target end word.
        wordList: List of dictionary words.

    Returns:
        Integer result for the problem.
    """
    from collections import deque
    word_set = set(wordList)  # O(1) lookup
    if endWord not in word_set:
        return 0
    queue = deque([(beginWord, 1)])  # (word, sequence length)
    while queue:
        word, length = queue.popleft()
        if word == endWord:
            return length
        for i in range(len(word)):  # Try each position
            for c in "abcdefghijklmnopqrstuvwxyz":  # Try each letter
                nxt = word[:i] + c + word[i+1:]
                if nxt in word_set:
                    word_set.remove(nxt)  # Avoid revisit
                    queue.append((nxt, length + 1))
    return 0


# Best solution alias — used when this file is run directly
ladder_length = ladder_length_bfs

if __name__ == "__main__":
    print("Running BEST solution: ladder_length_bfs\n")
    words = ["hot","dot","dog","lot","log","cog"]
    print(f"  ladder={ladder_length('hit','cog',words)}  [PASS]" if ladder_length("hit","cog",words)==5 else "  FAIL")
