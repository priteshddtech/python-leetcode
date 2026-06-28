"""
LeetCode #647 - Palindromic Substrings
Difficulty: Medium
Category: Dynamic Programming (1D)
URL: https://leetcode.com/problems/palindromic-substrings/

QUESTION:
    Count how many palindromic substrings s has.
"""

def count_substrings_expand(s: str) -> int:
    """
    Expand around centers

    Args:
        s: Input string.

    Returns:
        Integer result for the problem.
    """
    count = 0  # Total palindromes

    def expand(l, r):
        nonlocal count
        while l >= 0 and r < len(s) and s[l] == s[r]:
            count += 1  # Found palindrome s[l:r+1]
            l -= 1
            r += 1

    for i in range(len(s)):
        expand(i, i)  # Odd centers
        expand(i, i + 1)  # Even centers
    return count


# Best solution alias — used when this file is run directly
count_substrings = count_substrings_expand

if __name__ == "__main__":
    print("Running BEST solution: count_substrings_expand\n")
    print(f"  count={count_substrings('aaa')}  [PASS]" if count_substrings('aaa')==6 else "  FAIL")
