"""
LeetCode #90 - Subsets II
Difficulty: Medium
Category: Backtracking
URL: https://leetcode.com/problems/subsets-ii/

QUESTION:
    Return all unique subsets with possible duplicate integers.
"""

def subsets_with_dup(nums: list[int]) -> list[list[int]]:
    """
    Sort + skip duplicates

    Args:
        nums: Input list of integers.

    Returns:
        List of integer lists (combinations, intervals, etc.).
    """
    nums.sort()  # Group duplicates
    result = []

    def backtrack(start, path):
        result.append(path[:])
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:  # Skip duplicate branch
                continue
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()

    backtrack(0, [])
    return result


# Best solution alias — used when this file is run directly
subsets_with_dup = subsets_with_dup

if __name__ == "__main__":
    print("Running BEST solution: subsets_with_dup\n")
    result = sorted([tuple(s) for s in subsets_with_dup([1,2,2])])
    print(f"  subsets count={len(result)}  [{'PASS' if len(result)==6 else 'FAIL'}]")
