"""
LeetCode #5 - Longest Palindromic Substring
Difficulty: Medium
Category: Dynamic Programming (1D)
URL: https://leetcode.com/problems/longest-palindromic-substring/

QUESTION:
    Return longest palindromic substring in s.
"""

def longest_palindrome_expand(s: str) -> str:
    """
    Expand around center

    Complexity: O(n²)

    Args:
        s: Input string.

    Returns:
        String result for the problem.
    """
    start = end = 0  # Best palindrome bounds

    def expand(l, r):
        while l >= 0 and r < len(s) and s[l] == s[r]:  # Expand while match
            l -= 1
            r += 1
        return l + 1, r - 1  # Inclusive bounds

    for i in range(len(s)):  # Each center
        l1, r1 = expand(i, i)  # Odd length
        l2, r2 = expand(i, i + 1)  # Even length
        if r1 - l1 > end - start:
            start, end = l1, r1
        if r2 - l2 > end - start:
            start, end = l2, r2
    return s[start : end + 1]


# Best solution alias — used when this file is run directly
longest_palindrome = longest_palindrome_expand

if __name__ == "__main__":
    print("Running BEST solution: longest_palindrome_expand\n")
    print(f"  palindrome={longest_palindrome('babad')!r}  [PASS]" if longest_palindrome('babad') in ('bab','aba') else "  FAIL")
