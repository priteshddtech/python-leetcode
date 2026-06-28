"""
LeetCode #53 - Maximum Subarray
Difficulty: Medium
Category: Dynamic Programming (1D)
URL: https://leetcode.com/problems/maximum-subarray/

QUESTION:
    Find contiguous subarray with largest sum (Kadane's).
"""

def max_subarray_brute(nums: list[int]) -> int:
    """
    Brute force

    Complexity: O(n²)

    Args:
        nums: Input list of integers.

    Returns:
        Integer result for the problem.
    """
    best = float("-inf")
    for i in range(len(nums)):
        cur = 0
        for j in range(i, len(nums)):
            cur += nums[j]
            best = max(best, cur)
    return best

def max_subarray_kadane(nums: list[int]) -> int:
    """
    Kadane's algorithm

    Complexity: O(n)

    Args:
        nums: Input list of integers.

    Returns:
        Integer result for the problem.
    """
    best = cur = nums[0]  # Global and running max
    for num in nums[1:]:  # Extend or restart
        cur = max(num, cur + num)
        best = max(best, cur)
    return best


# Best solution alias — used when this file is run directly
max_subarray = max_subarray_kadane

if __name__ == "__main__":
    print("Running BEST solution: max_subarray_kadane\n")
    print(f"  max={max_subarray([-2,1,-3,4,-1,2,1,-5,4])}  [PASS]" if max_subarray([-2,1,-3,4,-1,2,1,-5,4])==6 else "  FAIL")
