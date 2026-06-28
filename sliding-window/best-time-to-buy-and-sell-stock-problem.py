"""
LeetCode #121 - Best Time to Buy and Sell Stock
Difficulty: Easy
Category: Sliding Window
URL: https://leetcode.com/problems/best-time-to-buy-and-sell-stock/

QUESTION:
    Find max profit from one buy and one sell. You must buy before you sell.
"""

def max_profit_brute(prices: list[int]) -> int:
    """
    Try every buy/sell pair

    Complexity: O(n²)

    Args:
        prices: Prices (list[int]).

    Returns:
        Integer result for the problem.
    """
    best = 0
    for i in range(len(prices)):
        for j in range(i + 1, len(prices)):
            best = max(best, prices[j] - prices[i])
    return best

def max_profit_sliding_min(prices: list[int]) -> int:
    """
    Track min price so far

    Complexity: O(n)

    Args:
        prices: Prices (list[int]).

    Returns:
        Integer result for the problem.
    """
    min_price = float("inf")  # Cheapest buy seen
    best = 0  # Max profit
    for price in prices:  # Each day
        min_price = min(min_price, price)  # Update cheapest buy
        best = max(best, price - min_price)  # Sell today profit
    return best


# Best solution alias — used when this file is run directly
max_profit = max_profit_sliding_min

if __name__ == "__main__":
    print("Running BEST solution: max_profit_sliding_min\n")
    tests = [([7,1,5,3,6,4], 5), ([7,6,4,3,1], 0)]
    for prices, expected in tests:
        result = max_profit(prices)
        status = "PASS" if result == expected else "FAIL"
        print(f"  prices={prices} -> {result}  [{status}]")
