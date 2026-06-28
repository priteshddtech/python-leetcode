"""
LeetCode #213 - House Robber II
Difficulty: Medium
Category: Dynamic Programming (1D)
URL: https://leetcode.com/problems/house-robber-ii/

QUESTION:
    Houses in circle — first and last cannot both be robbed.
"""

def rob_circular(nums: list[int]) -> int:
    """
    Rob line twice excluding ends

    Args:
        nums: Input list of integers.

    Returns:
        Integer result for the problem.
    """
    if len(nums) == 1:
        return nums[0]

    def rob_line(arr):
        a = b = 0  # DP rolling
        for x in arr:
            a, b = b, max(b, a + x)
        return b

    return max(rob_line(nums[:-1]), rob_line(nums[1:]))  # Exclude last or first


# Best solution alias — used when this file is run directly
rob2 = rob_circular

if __name__ == "__main__":
    print("Running BEST solution: rob_circular\n")
    print(f"  rob2={rob2([2,3,2])}  [PASS]" if rob2([2,3,2])==3 else "  FAIL")
