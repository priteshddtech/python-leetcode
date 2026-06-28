"""
LeetCode #139 - Word Break
Difficulty: Medium
Category: Dynamic Programming (1D)
URL: https://leetcode.com/problems/word-break/

QUESTION:
    Return true if s can be segmented into dictionary words.
"""

def word_break_dp(s: str, wordDict: list[str]) -> bool:
    """
    DP boolean reachable

    Args:
        s: Input string.
        wordDict: Dictionary of valid words.

    Returns:
        True if the condition holds; otherwise False.
    """
    words = set(wordDict)  # O(1) lookup
    dp = [False] * (len(s) + 1)  # dp[i] = prefix s[:i] breakable
    dp[0] = True  # Empty string ok
    for i in range(1, len(s) + 1):  # Each prefix length
        for j in range(i):  # Split at j
            if dp[j] and s[j:i] in words:  # Valid word ending at i
                dp[i] = True
                break
    return dp[len(s)]


# Best solution alias — used when this file is run directly
word_break = word_break_dp

if __name__ == "__main__":
    print("Running BEST solution: word_break_dp\n")
    print(f"  break={word_break('leetcode',['leet','code'])}  [PASS]" if word_break('leetcode',['leet','code']) else "  FAIL")
