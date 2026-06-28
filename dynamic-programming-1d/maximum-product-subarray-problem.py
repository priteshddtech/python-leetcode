"""
LeetCode #152 - Maximum Product Subarray
Difficulty: Medium
Category: Dynamic Programming (1D)
URL: https://leetcode.com/problems/maximum-product-subarray/

QUESTION:
    Find contiguous subarray with largest product.
"""

def max_product_dp(nums: list[int]) -> int:
    """
    Track max and min product

    Args:
        nums: Input list of integers.

    Returns:
        Integer result for the problem.
    """
    best = nums[0]  # Global max
    cur_max = cur_min = nums[0]  # Running max/min ending here
    for num in nums[1:]:  # Rest of array
        if num < 0:  # Swap — negative flips max/min
            cur_max, cur_min = cur_min, cur_max
        cur_max = max(num, cur_max * num)  # Extend or restart max
        cur_min = min(num, cur_min * num)  # Extend or restart min
        best = max(best, cur_max)  # Update answer
    return best


# Best solution alias — used when this file is run directly
max_product = max_product_dp

if __name__ == "__main__":
    print("Running BEST solution: max_product_dp\n")
    print(f"  product={max_product([2,3,-2,4])}  [PASS]" if max_product([2,3,-2,4])==6 else "  FAIL")
