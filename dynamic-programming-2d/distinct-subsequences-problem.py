"""
LeetCode #115 - Distinct Subsequences
Difficulty: Hard
Category: Dynamic Programming (2D)
URL: https://leetcode.com/problems/distinct-subsequences/

QUESTION:
    Count distinct subsequences of s equal to t.
"""

def num_distinct_dp(s: str, t: str) -> int:
    """
    2D DP count

    Args:
        s: Input string.
        t: Second input string.

    Returns:
        Integer result for the problem.
    """
    m, n = len(s), len(t)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = 1  # Empty t from any prefix of s
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            dp[i][j] = dp[i-1][j]  # Skip s[i-1]
            if s[i-1] == t[j-1]:  # Use s[i-1] to match t[j-1]
                dp[i][j] += dp[i-1][j-1]
    return dp[m][n]


# Best solution alias — used when this file is run directly
num_distinct = num_distinct_dp

if __name__ == "__main__":
    print("Running BEST solution: num_distinct_dp\n")
    print(f"  distinct={num_distinct('rabbbit','rabbit')}  [PASS]" if num_distinct('rabbbit','rabbit')==3 else "  FAIL")
