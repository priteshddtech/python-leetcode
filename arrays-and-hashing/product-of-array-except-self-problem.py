"""
LeetCode #238 - Product of Array Except Self
Difficulty: Medium
Category: Arrays & Hashing
URL: https://leetcode.com/problems/product-of-array-except-self/

QUESTION:
    Return an array answer where answer[i] is the product of all elements except nums[i]. No division.
"""

def product_except_self_division(nums: list[int]) -> list[int]:
    """
    Total product / nums[i] (uses division

    Args:
        nums: Input list of integers.

    Returns:
        List of integers matching the problem output.
    """
    total = 1  # Product of all
    zeros = 0  # Count zeros
    for n in nums:
        if n == 0:
            zeros += 1
        else:
            total *= n
    result = []
    for n in nums:
        if zeros > 1:
            result.append(0)
        elif zeros == 1:
            result.append(total if n == 0 else 0)
        else:
            result.append(total // n)
    return result

def product_except_self_prefix_suffix(nums: list[int]) -> list[int]:
    """
    Prefix + suffix products

    Complexity: O(n)

    Args:
        nums: Input list of integers.

    Returns:
        List of integers matching the problem output.
    """
    n = len(nums)  # Array length
    result = [1] * n  # Output array
    prefix = 1  # Product of all left of i
    for i in range(n):  # Build prefix products
        result[i] = prefix  # Everything before i
        prefix *= nums[i]  # Extend prefix
    suffix = 1  # Product of all right of i
    for i in range(n - 1, -1, -1):  # Right to left
        result[i] *= suffix  # Multiply by right side
        suffix *= nums[i]  # Extend suffix
    return result


# Best solution alias — used when this file is run directly
product_except_self = product_except_self_prefix_suffix

if __name__ == "__main__":
    print("Running BEST solution: product_except_self_prefix_suffix\n")
    tests = [([1,2,3,4], [24,12,8,6]), ([-1,1,0,-3,3], [0,0,9,0,0])]
    for nums, expected in tests:
        result = product_except_self(nums)
        status = "PASS" if result == expected else "FAIL"
        print(f"  nums={nums} -> {result}  [{status}]")
