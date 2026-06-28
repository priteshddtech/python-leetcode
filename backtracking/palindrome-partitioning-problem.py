"""
LeetCode #131 - Palindrome Partitioning
Difficulty: Medium
Category: Backtracking
URL: https://leetcode.com/problems/palindrome-partitioning/

QUESTION:
    Partition s so every substring is a palindrome; return all partitions.
"""

def partition_backtrack(s: str) -> list[list[str]]:
    """
    Backtrack with palindrome check

    Args:
        s: Input string.

    Returns:
        List of string lists.
    """
    result = []  # All partitions

    def is_pal(sub):
        return sub == sub[::-1]

    def backtrack(start, path):
        if start == len(s):  # Used whole string
            result.append(path[:])
            return
        for end in range(start + 1, len(s) + 1):  # Try cuts
            piece = s[start:end]
            if is_pal(piece):  # Valid palindrome piece
                path.append(piece)
                backtrack(end, path)
                path.pop()

    backtrack(0, [])
    return result


# Best solution alias — used when this file is run directly
partition = partition_backtrack

if __name__ == "__main__":
    print("Running BEST solution: partition_backtrack\n")
    result = partition("aab")
    print(f"  partitions={result}  [PASS]" if result == [["a","a","b"],["aa","b"]] else "  FAIL")
