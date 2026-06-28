"""
LeetCode #242 - Valid Anagram
Difficulty: Easy
Category: Arrays & Hashing
URL: https://leetcode.com/problems/valid-anagram/

QUESTION:
    Given two strings s and t, return true if t is an anagram of s.
"""

def is_anagram_sort(s: str, t: str) -> bool:
    """
    Sort both strings

    Complexity: O(n log n)

    Args:
        s: Input string.
        t: Second input string.

    Returns:
        True if the condition holds; otherwise False.
    """
    if len(s) != len(t):  # Different lengths cannot be anagrams
        return False
    return sorted(s) == sorted(t)  # Same chars when sorted

def is_anagram_count(s: str, t: str) -> bool:
    """
    Character frequency count

    Complexity: O(n)

    Args:
        s: Input string.
        t: Second input string.

    Returns:
        True if the condition holds; otherwise False.
    """
    if len(s) != len(t):  # Length must match
        return False
    count = {}  # char -> frequency in s
    for c in s:  # Count chars in s
        count[c] = count.get(c, 0) + 1
    for c in t:  # Subtract using t
        if c not in count:  # Extra char in t
            return False
        count[c] -= 1  # Use one occurrence
        if count[c] < 0:  # Too many of this char in t
            return False
    return True


# Best solution alias — used when this file is run directly
is_anagram = is_anagram_count

if __name__ == "__main__":
    print("Running BEST solution: is_anagram_count\n")
    tests = [("anagram", "nagaram", True), ("rat", "car", False), ("a", "a", True)]
    for s, t, expected in tests:
        result = is_anagram(s, t)
        status = "PASS" if result == expected else "FAIL"
        print(f"  s={s!r}, t={t!r} -> {result}  [{status}]")
