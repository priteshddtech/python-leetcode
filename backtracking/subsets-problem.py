"""
LeetCode #78 - Subsets
Difficulty: Medium
Category: Backtracking
URL: https://leetcode.com/problems/subsets/

QUESTION:
    Return all possible subsets (power set) of distinct integers.
"""

def subsets_backtrack(nums: list[int]) -> list[list[int]]:
    """
    Backtracking include/exclude

    Args:
        nums: Input list of integers.

    Returns:
        List of integer lists (combinations, intervals, etc.).
    """
    result = []  # All subsets

    def backtrack(start, path):
        result.append(path[:])  # Copy current subset
        for i in range(start, len(nums)):  # Choose next element
            path.append(nums[i])  # Include nums[i]
            backtrack(i + 1, path)  # Explore further
            path.pop()  # Backtrack

    backtrack(0, [])
    return result


# Best solution alias — used when this file is run directly
subsets = subsets_backtrack

if __name__ == "__main__":
    print("Running BEST solution: subsets_backtrack\n")
    result = sorted([sorted(s) for s in subsets([1,2,3])])
    expected = sorted([sorted(s) for s in [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]])
    print(f"  subsets ok  [{'PASS' if result==expected else 'FAIL'}]")
