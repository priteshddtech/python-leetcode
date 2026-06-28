"""
LeetCode #46 - Permutations
Difficulty: Medium
Category: Backtracking
URL: https://leetcode.com/problems/permutations/

QUESTION:
    Return all permutations of distinct integers.
"""

def permute_backtrack(nums: list[int]) -> list[list[int]]:
    """
    Backtracking with used set

    Args:
        nums: Input list of integers.

    Returns:
        List of integer lists (combinations, intervals, etc.).
    """
    result = []  # All permutations

    def backtrack(path, used):
        if len(path) == len(nums):  # Full permutation
            result.append(path[:])
            return
        for i, num in enumerate(nums):
            if used[i]:  # Already in path
                continue
            used[i] = True  # Choose nums[i]
            path.append(num)
            backtrack(path, used)
            path.pop()  # Undo choice
            used[i] = False

    backtrack([], [False] * len(nums))
    return result


# Best solution alias — used when this file is run directly
permute = permute_backtrack

if __name__ == "__main__":
    print("Running BEST solution: permute_backtrack\n")
    result = sorted([tuple(p) for p in permute([1,2,3])])
    print(f"  perms count={len(result)}  [{'PASS' if len(result)==6 else 'FAIL'}]")
