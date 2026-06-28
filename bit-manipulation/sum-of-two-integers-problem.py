"""
LeetCode #371 - Sum of Two Integers
Difficulty: Medium
Category: Bit Manipulation
URL: https://leetcode.com/problems/sum-of-two-integers/

QUESTION:
    Add two integers without using + or - operators.
"""

def get_sum_bits(a: int, b: int) -> int:
    """
    XOR sum + AND carry loop

    Args:
        a: A (int).
        b: B (int).

    Returns:
        Integer result for the problem.
    """
    mask = 0xFFFFFFFF  # 32-bit mask
    while b:  # While carry remains
        carry = (a & b) << 1  # Carry bits shifted left
        a = (a ^ b) & mask  # Sum without carry
        b = carry & mask  # Next carry
    return a if a <= 0x7FFFFFFF else ~(a ^ mask)  # Handle sign


# Best solution alias — used when this file is run directly
get_sum = get_sum_bits

if __name__ == "__main__":
    print("Running BEST solution: get_sum_bits\n")
    print(f"  sum={get_sum(1,2)}  [PASS]" if get_sum(1,2)==3 else "  FAIL")
