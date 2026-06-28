"""
LeetCode #91 - Decode Ways
Difficulty: Medium
Category: Dynamic Programming (1D)
URL: https://leetcode.com/problems/decode-ways/

QUESTION:
    Count ways to decode digit string (A=1..Z=26).
"""

def num_decodings_dp(s: str) -> int:
    """
    DP with prev/prev2

    Args:
        s: Input string.

    Returns:
        Integer result for the problem.
    """
    if not s or s[0] == "0":
        return 0
    prev2, prev1 = 1, 1  # ways[i-2], ways[i-1]
    for i in range(1, len(s)):  # From second char
        if s[i] == "0":  # Invalid alone
            curr = 0 if s[i-1] not in "12" else prev2  # Must pair with prev
        else:
            curr = prev1  # Single digit decode
            if 10 <= int(s[i-1:i+1]) <= 26:  # Valid two-digit
                curr += prev2
        prev2, prev1 = prev1, curr
    return prev1


# Best solution alias — used when this file is run directly
num_decodings = num_decodings_dp

if __name__ == "__main__":
    print("Running BEST solution: num_decodings_dp\n")
    print(f"  ways={num_decodings('12')}  [PASS]" if num_decodings('12')==2 else "  FAIL")
