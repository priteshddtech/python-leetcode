"""
LeetCode #39 - Combination Sum
Difficulty: Medium
Category: Backtracking
URL: https://leetcode.com/problems/combination-sum/

QUESTION:
    Find all unique combinations where candidates sum to target (reuse allowed).
"""

def combination_sum_backtrack(candidates: list[int], target: int) -> list[list[int]]:
    """
    Backtracking with reuse

    Args:
        candidates: List of candidate numbers.
        target: Target integer value.

    Returns:
        List of integer lists (combinations, intervals, etc.).
    """
    result = []  # Valid combinations

    def backtrack(start, remain, path):
        if remain == 0:  # Exact sum
            result.append(path[:])
            return
        if remain < 0:
            return
        for i in range(start, len(candidates)):  # Avoid duplicate combos
            path.append(candidates[i])
            backtrack(i, remain - candidates[i], path)  # Reuse same index
            path.pop()

    backtrack(0, target, [])
    return result


# Best solution alias — used when this file is run directly
combination_sum = combination_sum_backtrack

if __name__ == "__main__":
    print("Running BEST solution: combination_sum_backtrack\n")
    result = sorted([sorted(c) for c in combination_sum([2,3,6,7], 7)])
    print(f"  combos={result}  [PASS]" if result == [[2,2,3],[7]] else "  FAIL")
