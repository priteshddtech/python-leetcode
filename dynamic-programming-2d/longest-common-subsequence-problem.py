"""
LeetCode #1143 - Longest Common Subsequence
Difficulty: Medium
Category: Dynamic Programming (2D)
URL: https://leetcode.com/problems/longest-common-subsequence/

QUESTION:
    Return length of longest common subsequence of two strings.
"""

def longest_common_subsequence_dp(text1: str, text2: str) -> int:
    """
    2D DP table

    Args:
        text1: First string for comparison.
        text2: Second string for comparison.

    Returns:
        Integer result for the problem.
    """
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]  # dp[i][j] LCS of prefixes
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i-1] == text2[j-1]:  # Chars match
                dp[i][j] = dp[i-1][j-1] + 1
            else:  # Skip one char
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]


# Best solution alias — used when this file is run directly
longest_common_subsequence = longest_common_subsequence_dp

if __name__ == "__main__":
    print("Running BEST solution: longest_common_subsequence_dp\n")
    print(f"  lcs={longest_common_subsequence('abcde','ace')}  [PASS]" if longest_common_subsequence('abcde','ace')==3 else "  FAIL")
