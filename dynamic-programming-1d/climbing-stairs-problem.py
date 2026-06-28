"""
LeetCode #70 - Climbing Stairs
Difficulty: Easy
Category: Dynamic Programming (1D)
URL: https://leetcode.com/problems/climbing-stairs/

QUESTION:
    Return distinct ways to climb n stairs taking 1 or 2 steps.
"""

def climb_stairs_recursive(n: int) -> int:
    """
    Memoized recursion

    Args:
        n: Size or count parameter.

    Returns:
        Integer result for the problem.
    """
    memo = {}
    def dfs(i):
        if i <= 2:
            return i
        if i not in memo:
            memo[i] = dfs(i-1) + dfs(i-2)
        return memo[i]
    return dfs(n)

def climb_stairs_dp(n: int) -> int:
    """
    Bottom-up Fibonacci

    Complexity: O(n), O(1)

    Args:
        n: Size or count parameter.

    Returns:
        Integer result for the problem.
    """
    if n <= 2:
        return n
    a, b = 1, 2  # ways for i-2 and i-1
    for _ in range(3, n + 1):  # Build up to n
        a, b = b, a + b  # Shift window
    return b


# Best solution alias — used when this file is run directly
climb_stairs = climb_stairs_dp

if __name__ == "__main__":
    print("Running BEST solution: climb_stairs_dp\n")
    tests = [(2,2),(3,3),(5,8)]
    for n, exp in tests:
        print(f"  n={n} -> {climb_stairs(n)}  [{'PASS' if climb_stairs(n)==exp else 'FAIL'}]")
