"""
LeetCode #338 - Counting Bits
Difficulty: Easy
Category: Bit Manipulation
URL: https://leetcode.com/problems/counting-bits/

QUESTION:
    Return array ans where ans[i] is number of 1's in binary i.
"""

def count_bits_dp(n: int) -> list[int]:
    """
    DP ans[i] = ans[i>>1] + (i&1)

    Args:
        n: Size or count parameter.

    Returns:
        List of integers matching the problem output.
    """
    ans = [0] * (n + 1)  # Result array
    for i in range(1, n + 1):
        ans[i] = ans[i >> 1] + (i & 1)  # Drop last bit + check LSB
    return ans


# Best solution alias — used when this file is run directly
count_bits = count_bits_dp

if __name__ == "__main__":
    print("Running BEST solution: count_bits_dp\n")
    print(f"  bits={count_bits(5)}  [PASS]" if count_bits(5)==[0,1,1,2,1,2] else "  FAIL")
