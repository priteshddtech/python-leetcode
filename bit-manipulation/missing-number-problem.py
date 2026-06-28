"""
LeetCode #268 - Missing Number
Difficulty: Easy
Category: Bit Manipulation
URL: https://leetcode.com/problems/missing-number/

QUESTION:
    Find missing number from array containing n distinct numbers in [0,n].
"""

def missing_number_sum(nums: list[int]) -> int:
    """
    Gauss sum formula

    Args:
        nums: Input list of integers.

    Returns:
        Integer result for the problem.
    """
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)

def missing_number_xor(nums: list[int]) -> int:
    """
    XOR all indices and values

    Args:
        nums: Input list of integers.

    Returns:
        Integer result for the problem.
    """
    result = len(nums)  # Start with n
    for i, num in enumerate(nums):
        result ^= i ^ num  # Cancel pairs, leave missing
    return result


# Best solution alias — used when this file is run directly
missing_number = missing_number_xor

if __name__ == "__main__":
    print("Running BEST solution: missing_number_xor\n")
    print(f"  missing={missing_number([3,0,1])}  [PASS]" if missing_number([3,0,1])==2 else "  FAIL")
