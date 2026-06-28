"""
LeetCode #300 - Longest Increasing Subsequence
Difficulty: Medium
Category: Dynamic Programming (1D)
URL: https://leetcode.com/problems/longest-increasing-subsequence/

QUESTION:
    Return length of longest strictly increasing subsequence.
"""

def length_of_lis_dp(nums: list[int]) -> int:
    """
    O(n²) DP

    Complexity: O(n²)

    Args:
        nums: Input list of integers.

    Returns:
        Integer result for the problem.
    """
    dp = [1] * len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)

def length_of_lis_patience(nums: list[int]) -> int:
    """
    Patience sorting / tails

    Complexity: O(n log n)

    Args:
        nums: Input list of integers.

    Returns:
        Integer result for the problem.
    """
    import bisect
    tails = []  # tails[i] = smallest tail of LIS len i+1
    for num in nums:
        pos = bisect.bisect_left(tails, num)  # Where num fits
        if pos == len(tails):
            tails.append(num)  # Extend LIS
        else:
            tails[pos] = num  # Improve tail
    return len(tails)


# Best solution alias — used when this file is run directly
length_of_lis = length_of_lis_patience

if __name__ == "__main__":
    print("Running BEST solution: length_of_lis_patience\n")
    print(f"  lis={length_of_lis([10,9,2,5,3,7,101,18])}  [PASS]" if length_of_lis([10,9,2,5,3,7,101,18])==4 else "  FAIL")
