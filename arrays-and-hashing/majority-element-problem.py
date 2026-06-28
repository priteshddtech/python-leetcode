"""
LeetCode #169 - Majority Element
Difficulty: Easy
Category: Arrays & Hashing
URL: https://leetcode.com/problems/majority-element/

QUESTION:
    Find the element that appears more than n/2 times (Boyer-Moore guaranteed).
"""

def majority_element_hash(nums: list[int]) -> int:
    """
    Hash map count

    Complexity: O(n)

    Args:
        nums: Input list of integers.

    Returns:
        Integer result for the problem.
    """
    from collections import Counter
    return Counter(nums).most_common(1)[0][0]  # Most frequent

def majority_element_boyer_moore(nums: list[int]) -> int:
    """
    Boyer-Moore voting

    Complexity: O(1)

    Args:
        nums: Input list of integers.

    Returns:
        Integer result for the problem.
    """
    candidate = None  # Current majority guess
    count = 0  # Vote balance
    for num in nums:  # One pass
        if count == 0:  # Reset candidate
            candidate = num
        count += 1 if num == candidate else -1  # Vote +/- 
    return candidate  # Guaranteed majority exists


# Best solution alias — used when this file is run directly
majority_element = majority_element_boyer_moore

if __name__ == "__main__":
    print("Running BEST solution: majority_element_boyer_moore\n")
    tests = [([3,2,3], 3), ([2,2,1,1,1,2,2], 2)]
    for nums, expected in tests:
        result = majority_element(nums)
        status = "PASS" if result == expected else "FAIL"
        print(f"  nums={nums} -> {result}  [{status}]")
