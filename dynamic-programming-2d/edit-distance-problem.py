"""
LeetCode #72 - Edit Distance
Difficulty: Medium
Category: Dynamic Programming (2D)
URL: https://leetcode.com/problems/edit-distance/

QUESTION:
    Minimum operations to convert word1 to word2 (insert/delete/replace).
"""

def min_distance_dp(word1: str, word2: str) -> int:
    """
    Classic Levenshtein DP

    Args:
        word1: First input word or string.
        word2: Second input word or string.

    Returns:
        Integer result for the problem.
    """
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i  # Delete all from word1
    for j in range(n + 1):
        dp[0][j] = j  # Insert all into word1
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:  # Match — no cost
                dp[i][j] = dp[i-1][j-1]
            else:  # Min of insert/delete/replace
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    return dp[m][n]


# Best solution alias — used when this file is run directly
min_distance = min_distance_dp

if __name__ == "__main__":
    print("Running BEST solution: min_distance_dp\n")
    print(f"  distance={min_distance('horse','ros')}  [PASS]" if min_distance('horse','ros')==3 else "  FAIL")
