"""
LeetCode #1 - Two Sum
Difficulty: Easy
Category: Arrays & Hashing
URL: https://leetcode.com/problems/two-sum/

QUESTION:
    Given an array of integers nums and an integer target, return indices of the
    two numbers such that they add up to target. Each input has exactly one solution.
"""

def two_sum_brute_force(nums: list[int], target: int) -> list[int]:
    """
    Brute force

    Args:
        nums: Input list of integers.
        target: Target integer value.

    Returns:
        List of integers matching the problem output.
    """
    n = len(nums)  # Length of the array
    for i in range(n):  # First index
        for j in range(i + 1, n):  # Second index after i
            if nums[i] + nums[j] == target:  # Pair sums to target
                return [i, j]  # Return indices
    return []  # No pair found

def two_sum_hash_map(nums: list[int], target: int) -> list[int]:
    """
    Hash map one-pass

    Complexity: O(n)

    Args:
        nums: Input list of integers.
        target: Target integer value.

    Returns:
        List of integers matching the problem output.
    """
    seen = {}  # value -> index
    for index, value in enumerate(nums):  # Walk array once
        complement = target - value  # Needed partner
        if complement in seen:  # Seen before?
            return [seen[complement], index]  # Return both indices
        seen[value] = index  # Store current value
    return []


# Best solution alias — used when this file is run directly
two_sum = two_sum_hash_map

if __name__ == "__main__":
    print("Running BEST solution: two_sum_hash_map\n")
    tests = [([2, 7, 11, 15], 9, [0, 1]), ([3, 2, 4], 6, [1, 2]), ([3, 3], 6, [0, 1])]
    for nums, target, expected in tests:
        result = two_sum(nums, target)
        status = "PASS" if sorted(result) == sorted(expected) else "FAIL"
        print(f"  nums={nums}, target={target} -> {result}  [{status}]")
