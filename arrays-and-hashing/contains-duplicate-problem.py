"""
LeetCode #217 - Contains Duplicate
Difficulty: Easy
Category: Arrays & Hashing
URL: https://leetcode.com/problems/contains-duplicate/

QUESTION:
    Given an integer array nums, return true if any value appears at least twice.
"""
def contains_duplicate_dict(nums: list[int]) -> bool:
    """
    Finding whether there are any duplicate values in the list using the dictionary
    Complexity: O(n)
    Args:
        nums: Input list of integers.
    Returns:
        True if the condition holds; otherwise False.
    """
    seen = {}
    for num in nums:
        if num in seen:
            return True
        seen[num] = True
    return False

def contains_duplicate_sort(nums: list[int]) -> bool:
    """
    Sort and check neighbors

    Complexity: O(n log n)

    Args:
        nums: Input list of integers.

    Returns:
        True if the condition holds; otherwise False.
    """
    nums.sort()  # Sort in place
    for i in range(1, len(nums)):  # Compare adjacent elements
        if nums[i] == nums[i - 1]:  # Duplicate found
            return True
    return False

def contains_duplicate_set(nums: list[int]) -> bool:
    """
    Hash set

    Complexity: O(n)

    Args:
        nums: Input list of integers.

    Returns:
        True if the condition holds; otherwise False.
    """
    seen = set()  # Track values we've seen
    for num in nums:  # Scan each number
        if num in seen:  # Already in set?
            return True  # Duplicate
        seen.add(num)  # Mark as seen
    return False


# Best solution alias — used when this file is run directly
contains_duplicate = contains_duplicate_set  # or contains_duplicate_dict

if __name__ == "__main__":
    print("Running BEST solution: contains_duplicate_set\n")
    tests = [([1, 2, 3, 1], True), ([1, 2, 3, 4], False), ([1, 1, 1, 3], True)]
    for nums, expected in tests:
        result = contains_duplicate(nums)
        status = "PASS" if result == expected else "FAIL"
        print(f"  nums={nums} -> {result}  [{status}]")
