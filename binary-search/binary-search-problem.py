"""
LeetCode #704 - Binary Search
Difficulty: Easy
Category: Binary Search
URL: https://leetcode.com/problems/binary-search/

QUESTION:
    Search target in sorted array. Return index or -1.
"""

def search_linear(nums: list[int], target: int) -> int:
    """
    Linear scan

    Complexity: O(n)

    Args:
        nums: Input list of integers.
        target: Target integer value.

    Returns:
        Integer result for the problem.
    """
    for i, num in enumerate(nums):
        if num == target:
            return i
    return -1

def search_binary(nums: list[int], target: int) -> int:
    """
    Classic binary search

    Complexity: O(log n)

    Args:
        nums: Input list of integers.
        target: Target integer value.

    Returns:
        Integer result for the problem.
    """
    left, right = 0, len(nums) - 1  # Search range
    while left <= right:  # While range valid
        mid = (left + right) // 2  # Middle index
        if nums[mid] == target:  # Found
            return mid
        if nums[mid] < target:  # Target in right half
            left = mid + 1
        else:  # Target in left half
            right = mid - 1
    return -1  # Not found


# Best solution alias — used when this file is run directly
search = search_binary

if __name__ == "__main__":
    print("Running BEST solution: search_binary\n")
    tests = [([-1,0,3,5,9,12], 9, 4), ([-1,0,3,5,9,12], 2, -1)]
    for nums, target, expected in tests:
        result = search(nums, target)
        status = "PASS" if result == expected else "FAIL"
        print(f"  target={target} -> index {result}  [{status}]")
