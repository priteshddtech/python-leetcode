"""
LeetCode #3 - Longest Substring Without Repeating Characters
Difficulty: Medium
Category: Sliding Window
URL: https://leetcode.com/problems/longest-substring-without-repeating-characters/

QUESTION:
    Find the length of the longest substring without repeating characters.
"""

def length_of_longest_substring_set(s: str) -> int:
    """
    Expand window with set

    Complexity: O(n)

    Args:
        s: Input string.

    Returns:
        Integer result for the problem.
    """
    seen = set()  # Chars in current window
    left = best = 0  # Window start and best length
    for right, c in enumerate(s):  # Expand right
        while c in seen:  # Shrink until valid
            seen.remove(s[left])
            left += 1
        seen.add(c)  # Include new char
        best = max(best, right - left + 1)  # Update best
    return best

def length_of_longest_substring_sliding(s: str) -> int:
    """
    Hash map jump left

    Complexity: O(n)

    Args:
        s: Input string.

    Returns:
        Integer result for the problem.
    """
    last = {}  # char -> last index seen
    left = best = 0  # Window start and best
    for right, c in enumerate(s):  # Expand window
        if c in last and last[c] >= left:  # Repeat inside window
            left = last[c] + 1  # Jump past duplicate
        last[c] = right  # Update last position
        best = max(best, right - left + 1)  # Track max length
    return best


# Best solution alias — used when this file is run directly
length_of_longest_substring = length_of_longest_substring_sliding

if __name__ == "__main__":
    print("Running BEST solution: length_of_longest_substring_sliding\n")
    tests = [("abcabcbb", 3), ("bbbbb", 1), ("pwwkew", 3)]
    for s, expected in tests:
        result = length_of_longest_substring(s)
        status = "PASS" if result == expected else "FAIL"
        print(f"  s={s!r} -> {result}  [{status}]")
