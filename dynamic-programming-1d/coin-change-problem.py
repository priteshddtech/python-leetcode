"""
LeetCode #322 - Coin Change
Difficulty: Medium
Category: Dynamic Programming (1D)
URL: https://leetcode.com/problems/coin-change/

QUESTION:
    Fewest coins needed to make amount, or -1.
"""

def coin_change_dp(coins: list[int], amount: int) -> int:
    """
    Bottom-up unbounded knapsack

    Args:
        coins: List of coin denominations.
        amount: Target amount or sum to reach.

    Returns:
        Integer result for the problem.
    """
    dp = [float("inf")] * (amount + 1)  # Min coins per amount
    dp[0] = 0  # Zero coins for amount 0
    for a in range(1, amount + 1):  # Each amount
        for c in coins:  # Try each coin
            if c <= a and dp[a - c] + 1 < dp[a]:
                dp[a] = dp[a - c] + 1  # Use coin c
    return dp[amount] if dp[amount] != float("inf") else -1


# Best solution alias — used when this file is run directly
coin_change = coin_change_dp

if __name__ == "__main__":
    print("Running BEST solution: coin_change_dp\n")
    print(f"  coins={coin_change([1,2,5],11)}  [PASS]" if coin_change([1,2,5],11)==3 else "  FAIL")
