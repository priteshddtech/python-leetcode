"""
LeetCode #128 - Longest Consecutive Sequence
Difficulty: Medium
Category: Arrays & Hashing
URL: https://leetcode.com/problems/longest-consecutive-sequence/

QUESTION:
    Return the length of the longest consecutive elements sequence in O(n) time.
"""

def longest_consecutive_sort(nums: list[int]) -> int:
    """
    Sort

    Complexity: O(n log n)

    Args:
        nums: Input list of integers.

    Returns:
        Integer result for the problem.
    """
    if not nums:
        return 0
    nums = sorted(set(nums))  # Unique sorted
    best = streak = 1
    for i in range(1, len(nums)):
        if nums[i] == nums[i-1] + 1:  # Consecutive
            streak += 1
            best = max(best, streak)
        else:
            streak = 1
    return best

def longest_consecutive_hashset(nums: list[int]) -> int:
    """
    Hash set streak from starts

    Complexity: O(n)

    Args:
        nums: Input list of integers.

    Returns:
        Integer result for the problem.
    """
    num_set = set(nums)  # O(1) lookup
    best = 0  # Longest streak
    for num in num_set:  # Only start at sequence beginnings
        if num - 1 not in num_set:  # No predecessor → start
            length = 1  # Current streak
            while num + length in num_set:  # Extend forward
                length += 1
            best = max(best, length)  # Update best
    return best


# Best solution alias — used when this file is run directly
longest_consecutive = longest_consecutive_hashset

if __name__ == "__main__":
    print("Running BEST solution: longest_consecutive_hashset\n")
    tests = [([100,4,200,1,3,2], 4), ([0,3,7,2,5,8,4,6,0,1], 9), ([], 0)]
    for nums, expected in tests:
        result = longest_consecutive(nums)
        status = "PASS" if result == expected else "FAIL"
        print(f"  nums={nums} -> {result}  [{status}]")
