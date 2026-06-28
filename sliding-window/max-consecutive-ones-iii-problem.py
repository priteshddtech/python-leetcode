"""
LeetCode #1004 - Max Consecutive Ones III
Difficulty: Medium
Category: Sliding Window
URL: https://leetcode.com/problems/max-consecutive-ones-iii/

QUESTION:
    Return max consecutive 1s if you can flip at most k 0s.
"""

def longest_ones_sliding(nums: list[int], k: int) -> int:
    """
    Sliding window counting zeros

    Args:
        nums: Input list of integers.
        k: Count or kth-element index.

    Returns:
        Integer result for the problem.
    """
    left = zeros = best = 0  # Window state
    for right, val in enumerate(nums):  # Expand
        if val == 0:  # Zero in window
            zeros += 1
        while zeros > k:  # Too many flips needed
            if nums[left] == 0:
                zeros -= 1
            left += 1
        best = max(best, right - left + 1)  # Valid window size
    return best


# Best solution alias — used when this file is run directly
longest_ones = longest_ones_sliding

if __name__ == "__main__":
    print("Running BEST solution: longest_ones_sliding\n")
    tests = [([1,1,1,0,0,0,1,1,1,1,0], 2, 6), ([0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], 3, 10)]
    for nums, k, expected in tests:
        result = longest_ones(nums, k)
        status = "PASS" if result == expected else "FAIL"
        print(f"  nums={nums}, k={k} -> {result}  [{status}]")
