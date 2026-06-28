"""
LeetCode #153 - Find Minimum in Rotated Sorted Array
Difficulty: Medium
Category: Binary Search
URL: https://leetcode.com/problems/find-minimum-in-rotated-sorted-array/

QUESTION:
    Find minimum element in rotated sorted array with distinct values.
"""

def find_min_rotated(nums: list[int]) -> int:
    """
    Binary search for rotation point

    Args:
        nums: Input list of integers.

    Returns:
        Integer result for the problem.
    """
    left, right = 0, len(nums) - 1  # Search range
    while left < right:  # Narrow to minimum
        mid = (left + right) // 2
        if nums[mid] > nums[right]:  # Min is in right half
            left = mid + 1
        else:  # Min is left including mid
            right = mid
    return nums[left]  # Minimum element


# Best solution alias — used when this file is run directly
find_min = find_min_rotated

if __name__ == "__main__":
    print("Running BEST solution: find_min_rotated\n")
    tests = [([3,4,5,1,2], 1), ([4,5,6,7,0,1,2], 0), ([11,13,15,17], 11)]
    for nums, expected in tests:
        result = find_min(nums)
        status = "PASS" if result == expected else "FAIL"
        print(f"  nums={nums} -> min={result}  [{status}]")
