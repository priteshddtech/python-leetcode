"""
LeetCode #198 - House Robber
Difficulty: Medium
Category: Dynamic Programming (1D)
URL: https://leetcode.com/problems/house-robber/

QUESTION:
    Max money robbing non-adjacent houses.
"""

def rob_dp(nums: list[int]) -> int:
    """
    DP rob/skip

    Complexity: O(n), O(1)

    Args:
        nums: Input list of integers.

    Returns:
        Integer result for the problem.
    """
    rob_prev, skip_prev = 0, 0  # Best if rob/skip previous house
    for num in nums:  # Each house
        rob_curr = skip_prev + num  # Rob current: must skip prev
        skip_curr = max(rob_prev, skip_prev)  # Skip: best so far
        rob_prev, skip_prev = rob_curr, skip_curr  # Advance
    return max(rob_prev, skip_prev)


# Best solution alias — used when this file is run directly
rob = rob_dp

if __name__ == "__main__":
    print("Running BEST solution: rob_dp\n")
    print(f"  rob={rob([1,2,3,1])}  [PASS]" if rob([1,2,3,1])==4 else "  FAIL")
