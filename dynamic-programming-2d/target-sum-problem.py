"""
LeetCode #494 - Target Sum
Difficulty: Medium
Category: Dynamic Programming (2D)
URL: https://leetcode.com/problems/target-sum/

QUESTION:
    Assign +/- to nums to reach target; count ways.
"""

def find_target_sum_ways_dp(nums: list[int], target: int) -> int:
    """
    Subset sum DP

    Args:
        nums: Input list of integers.
        target: Target integer value.

    Returns:
        Integer result for the problem.
    """
    total = sum(nums)
    if (total + target) % 2 or abs(target) > total:
        return 0
    subset = (total + target) // 2  # Need positive subset sum
    dp = [0] * (subset + 1)
    dp[0] = 1
    for num in nums:
        for s in range(subset, num - 1, -1):
            dp[s] += dp[s - num]
    return dp[subset]


# Best solution alias — used when this file is run directly
find_target_sum_ways = find_target_sum_ways_dp

if __name__ == "__main__":
    print("Running BEST solution: find_target_sum_ways_dp\n")
    print(f"  ways={find_target_sum_ways([1,1,1,1,1],3)}  [PASS]" if find_target_sum_ways([1,1,1,1,1],3)==5 else "  FAIL")
