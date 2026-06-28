"""
LeetCode #167 - Two Sum II - Input Array Is Sorted
Difficulty: Medium
Category: Two Pointers
URL: https://leetcode.com/problems/two-sum-ii-input-array-is-sorted/

QUESTION:
    Find two numbers in sorted array that add up to target. Return 1-indexed positions.
"""

def two_sum_ii_hash_map(numbers: list[int], target: int) -> list[int]:
    """
    Hash map

    Complexity: O(n)

    Args:
        numbers: Numbers (list[int]).
        target: Target integer value.

    Returns:
        List of integers matching the problem output.
    """
    seen = {}  # value -> 1-based index
    for i, num in enumerate(numbers, start=1):
        comp = target - num
        if comp in seen:
            return [seen[comp], i]
        seen[num] = i
    return []

def two_sum_ii_two_pointers(numbers: list[int], target: int) -> list[int]:
    """
    Two pointers

    Complexity: O(1)

    Args:
        numbers: Numbers (list[int]).
        target: Target integer value.

    Returns:
        List of integers matching the problem output.
    """
    left, right = 0, len(numbers) - 1  # Smallest and largest
    while left < right:  # Converge
        total = numbers[left] + numbers[right]  # Current sum
        if total == target:  # Found pair
            return [left + 1, right + 1]  # 1-indexed
        if total < target:  # Need larger sum
            left += 1
        else:  # Need smaller sum
            right -= 1
    return []


# Best solution alias — used when this file is run directly
two_sum_ii = two_sum_ii_two_pointers

if __name__ == "__main__":
    print("Running BEST solution: two_sum_ii_two_pointers\n")
    tests = [([2,7,11,15], 9, [1,2]), ([2,3,4], 6, [1,3])]
    for nums, target, expected in tests:
        result = two_sum_ii(nums, target)
        status = "PASS" if result == expected else "FAIL"
        print(f"  nums={nums}, target={target} -> {result}  [{status}]")
