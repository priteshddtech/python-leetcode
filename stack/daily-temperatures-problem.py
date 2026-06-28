"""
LeetCode #739 - Daily Temperatures
Difficulty: Medium
Category: Stack
URL: https://leetcode.com/problems/daily-temperatures/

QUESTION:
    Return array answer where answer[i] is days until a warmer temperature.
"""

def daily_temperatures_brute(temperatures: list[int]) -> list[int]:
    """
    Nested loops

    Complexity: O(n²)

    Args:
        temperatures: Temperatures (list[int]).

    Returns:
        List of integers matching the problem output.
    """
    n = len(temperatures)
    result = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if temperatures[j] > temperatures[i]:
                result[i] = j - i
                break
    return result

def daily_temperatures_monotonic(temperatures: list[int]) -> list[int]:
    """
    Monotonic decreasing stack

    Complexity: O(n)

    Args:
        temperatures: Temperatures (list[int]).

    Returns:
        List of integers matching the problem output.
    """
    n = len(temperatures)
    result = [0] * n  # Days to wait
    stack = []  # Indices with unresolved warmer day
    for i, temp in enumerate(temperatures):  # Process each day
        while stack and temperatures[stack[-1]] < temp:  # Warmer today
            prev = stack.pop()  # Previous cooler day resolved
            result[prev] = i - prev  # Days waited
        stack.append(i)  # Push current index
    return result


# Best solution alias — used when this file is run directly
daily_temperatures = daily_temperatures_monotonic

if __name__ == "__main__":
    print("Running BEST solution: daily_temperatures_monotonic\n")
    tests = [([73,74,75,71,69,72,76,73], [1,1,4,2,1,1,0,0])]
    for temps, expected in tests:
        result = daily_temperatures(temps)
        status = "PASS" if result == expected else "FAIL"
        print(f"  temps={temps} -> {result}  [{status}]")
