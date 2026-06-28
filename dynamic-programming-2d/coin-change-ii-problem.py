"""
LeetCode #518 - Coin Change II
Difficulty: Medium
Category: Dynamic Programming (2D)
URL: https://leetcode.com/problems/coin-change-ii/

QUESTION:
    Count combinations of coins that sum to amount.
"""

def change_combinations_dp(amount: int, coins: list[int]) -> int:
    """
    Unbounded knapsack count

    Args:
        amount: Target amount or sum to reach.
        coins: List of coin denominations.

    Returns:
        Integer result for the problem.
    """
    dp = [0] * (amount + 1)
    dp[0] = 1  # One way to make 0
    for coin in coins:  # Each coin type
        for a in range(coin, amount + 1):  # Forward — combinations not permutations
            dp[a] += dp[a - coin]
    return dp[amount]


# Best solution alias — used when this file is run directly
change = change_combinations_dp

if __name__ == "__main__":
    print("Running BEST solution: change_combinations_dp\n")
    print(f"  combos={change(5,[1,2,5])}  [PASS]" if change(5,[1,2,5])==4 else "  FAIL")
