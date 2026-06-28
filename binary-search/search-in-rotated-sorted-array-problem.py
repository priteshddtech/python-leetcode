"""
LeetCode #33 - Search in Rotated Sorted Array
Difficulty: Medium
Category: Binary Search
URL: https://leetcode.com/problems/search-in-rotated-sorted-array/

QUESTION:
    Search target in rotated sorted array. Return index or -1.
"""

def search_rotated(nums: list[int], target: int) -> int:
    """
    Binary search with sorted half check

    Args:
        nums: Input list of integers.
        target: Target integer value.

    Returns:
        Integer result for the problem.
    """
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:  # Found
            return mid
        if nums[left] <= nums[mid]:  # Left half sorted
            if nums[left] <= target < nums[mid]:  # Target in left
                right = mid - 1
            else:
                left = mid + 1
        else:  # Right half sorted
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    return -1


# Best solution alias — used when this file is run directly
search_rotated = search_rotated

if __name__ == "__main__":
    print("Running BEST solution: search_rotated\n")
    tests = [([4,5,6,7,0,1,2], 0, 4), ([4,5,6,7,0,1,2], 3, -1)]
    for nums, target, expected in tests:
        result = search_rotated(nums, target)
        status = "PASS" if result == expected else "FAIL"
        print(f"  target={target} -> index {result}  [{status}]")
