"""
LeetCode #416 - Partition Equal Subset Sum
Difficulty: Medium
Category: Dynamic Programming (1D)
URL: https://leetcode.com/problems/partition-equal-subset-sum/

QUESTION:
    Return true if array can partition into two equal sum subsets.
"""

def can_partition_dp(nums: list[int]) -> bool:
    """
    0/1 knapsack DP

    Args:
        nums: Input list of integers.

    Returns:
        True if the condition holds; otherwise False.
    """
    total = sum(nums)
    if total % 2:  # Odd sum impossible
        return False
    target = total // 2  # Need subset sum target
    dp = [False] * (target + 1)
    dp[0] = True  # Sum 0 always reachable
    for num in nums:  # Each number once
        for s in range(target, num - 1, -1):  # Backward to avoid reuse
            dp[s] = dp[s] or dp[s - num]
    return dp[target]


# Best solution alias — used when this file is run directly
can_partition = can_partition_dp

if __name__ == "__main__":
    print("Running BEST solution: can_partition_dp\n")
    print(f"  partition={can_partition([1,5,11,5])}  [PASS]" if can_partition([1,5,11,5]) else "  FAIL")
