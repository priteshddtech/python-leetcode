"""
LeetCode #15 - 3Sum
Difficulty: Medium
Category: Two Pointers
URL: https://leetcode.com/problems/3sum/

QUESTION:
    Return all unique triplets in nums that sum to zero.
"""

def three_sum_sorted(nums: list[int]) -> list[list[int]]:
    """
    Sort + fix one + two pointers

    Complexity: O(n²)

    Args:
        nums: Input list of integers.

    Returns:
        List of integer lists (combinations, intervals, etc.).
    """
    nums.sort()  # Enable two-pointer search
    result = []  # Unique triplets
    n = len(nums)
    for i in range(n - 2):  # Fix first element
        if i > 0 and nums[i] == nums[i - 1]:  # Skip duplicates
            continue
        left, right = i + 1, n - 1  # Pair search window
        while left < right:
            total = nums[i] + nums[left] + nums[right]  # Triplet sum
            if total == 0:  # Valid triplet
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:  # Dedupe left
                    left += 1
                while left < right and nums[right] == nums[right + 1]:  # Dedupe right
                    right -= 1
            elif total < 0:  # Too small
                left += 1
            else:  # Too large
                right -= 1
    return result


# Best solution alias — used when this file is run directly
three_sum = three_sum_sorted

if __name__ == "__main__":
    print("Running BEST solution: three_sum_sorted\n")
    result = three_sum([-1, 0, 1, 2, -1, -4])
    expected = sorted([[-1, -1, 2], [-1, 0, 1]])
    print(f"  result={sorted(result)}  [{'PASS' if sorted(result) == expected else 'FAIL'}]")
