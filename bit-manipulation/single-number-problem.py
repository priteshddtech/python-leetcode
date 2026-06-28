"""
LeetCode #136 - Single Number
Difficulty: Easy
Category: Bit Manipulation
URL: https://leetcode.com/problems/single-number/

QUESTION:
    Every element appears twice except one. Find it in O(n) O(1).
"""

def single_number_hash(nums: list[int]) -> int:
    """
    Hash set add/remove

    Complexity: O(n)

    Args:
        nums: Input list of integers.

    Returns:
        Integer result for the problem.
    """
    seen = set()
    for n in nums:
        if n in seen:
            seen.remove(n)
        else:
            seen.add(n)
    return seen.pop()

def single_number_xor(nums: list[int]) -> int:
    """
    XOR cancels pairs

    Complexity: O(1)

    Args:
        nums: Input list of integers.

    Returns:
        Integer result for the problem.
    """
    result = 0  # XOR accumulator
    for n in nums:
        result ^= n  # a^a=0, leftover is single
    return result


# Best solution alias — used when this file is run directly
single_number = single_number_xor

if __name__ == "__main__":
    print("Running BEST solution: single_number_xor\n")
    print(f"  single={single_number([2,2,1])}  [PASS]" if single_number([2,2,1])==1 else "  FAIL")
