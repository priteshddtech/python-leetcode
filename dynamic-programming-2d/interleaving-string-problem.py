"""
LeetCode #97 - Interleaving String
Difficulty: Medium
Category: Dynamic Programming (2D)
URL: https://leetcode.com/problems/interleaving-string/

QUESTION:
    Return true if s3 is interleaving of s1 and s2.
"""

def is_interleave_dp(s1: str, s2: str, s3: str) -> bool:
    """
    2D DP

    Args:
        s1: S1 (str).
        s2: S2 (str).
        s3: S3 (str).

    Returns:
        True if the condition holds; otherwise False.
    """
    if len(s1) + len(s2) != len(s3):
        return False
    dp = [[False] * (len(s2) + 1) for _ in range(len(s1) + 1)]
    dp[0][0] = True
    for i in range(len(s1) + 1):
        for j in range(len(s2) + 1):
            if i > 0 and s1[i-1] == s3[i+j-1]:
                dp[i][j] |= dp[i-1][j]
            if j > 0 and s2[j-1] == s3[i+j-1]:
                dp[i][j] |= dp[i][j-1]
    return dp[len(s1)][len(s2)]


# Best solution alias — used when this file is run directly
is_interleave = is_interleave_dp

if __name__ == "__main__":
    print("Running BEST solution: is_interleave_dp\n")
    print(f"  interleave={is_interleave('aabcc','dbbca','aadbbcbcac')}  [PASS]" if is_interleave('aabcc','dbbca','aadbbcbcac') else "  FAIL")
