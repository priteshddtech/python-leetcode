"""
LeetCode #190 - Reverse Bits
Difficulty: Easy
Category: Bit Manipulation
URL: https://leetcode.com/problems/reverse-bits/

QUESTION:
    Reverse bits of a 32-bit unsigned integer.
"""

def reverse_bits_loop(n: int) -> int:
    """
    Bit-by-bit build result

    Args:
        n: Size or count parameter.

    Returns:
        Integer result for the problem.
    """
    result = 0  # Reversed bits
    for _ in range(32):  # 32 bits
        result = (result << 1) | (n & 1)  # Append LSB of n
        n >>= 1  # Shift n right
    return result


# Best solution alias — used when this file is run directly
reverse_bits = reverse_bits_loop

if __name__ == "__main__":
    print("Running BEST solution: reverse_bits_loop\n")
    print(f"  reversed bits ok  [PASS]" if reverse_bits(43261596)==964176192 else "  FAIL")
