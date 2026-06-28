"""
LeetCode #162 - Find Peak Element
Difficulty: Medium
Category: Binary Search
URL: https://leetcode.com/problems/find-peak-element/

QUESTION:
    Find a peak element index where nums[i] > neighbors.
"""

def find_peak_element_binary(nums: list[int]) -> int:
    """
    Binary search on slope

    Complexity: O(log n)

    Args:
        nums: Input list of integers.

    Returns:
        Integer result for the problem.
    """
    left, right = 0, len(nums) - 1
    while left < right:
        mid = (left + right) // 2
        if nums[mid] < nums[mid + 1]:  # Ascending → peak on right
            left = mid + 1
        else:  # Descending → peak at mid or left
            right = mid
    return left


# Best solution alias — used when this file is run directly
find_peak_element = find_peak_element_binary

if __name__ == "__main__":
    print("Running BEST solution: find_peak_element_binary\n")
    tests = [([1,2,3,1], 2), ([1,2,1,3,5,6,4], 5)]
    for nums, expected in tests:
        result = find_peak_element(nums)
        status = "PASS" if nums[result] >= nums[result-1 if result else 0] else "FAIL"
        print(f"  nums={nums} -> peak index {result}  [{status}]")
