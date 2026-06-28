"""
LeetCode #40 - Combination Sum II
Difficulty: Medium
Category: Backtracking
URL: https://leetcode.com/problems/combination-sum-ii/

QUESTION:
    Combinations summing to target; each candidate used once; duplicates in input.
"""

def combination_sum2(candidates: list[int], target: int) -> list[list[int]]:
    """
    Sort + backtrack skip dupes

    Args:
        candidates: List of candidate numbers.
        target: Target integer value.

    Returns:
        List of integer lists (combinations, intervals, etc.).
    """
    candidates.sort()
    result = []

    def backtrack(start, remain, path):
        if remain == 0:
            result.append(path[:])
            return
        for i in range(start, len(candidates)):
            if i > start and candidates[i] == candidates[i - 1]:
                continue
            if candidates[i] > remain:
                break
            path.append(candidates[i])
            backtrack(i + 1, remain - candidates[i], path)
            path.pop()

    backtrack(0, target, [])
    return result


# Best solution alias — used when this file is run directly
combination_sum2 = combination_sum2

if __name__ == "__main__":
    print("Running BEST solution: combination_sum2\n")
    result = sorted([sorted(c) for c in combination_sum2([10,1,2,7,6,1,5], 8)])
    print(f"  combos={result}  [PASS]" if result == [[1,1,6],[1,2,5],[1,7],[2,6]] else "  FAIL")
