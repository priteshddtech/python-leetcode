"""
LeetCode #875 - Koko Eating Bananas
Difficulty: Medium
Category: Binary Search
URL: https://leetcode.com/problems/koko-eating-bananas/

QUESTION:
    Return minimum eating speed k to finish all piles within h hours.
"""

def min_eating_speed_binary(piles: list[int], h: int) -> int:
    """
    Binary search on answer

    Args:
        piles: List of pile sizes.
        h: Hour/time budget or height limit.

    Returns:
        Integer result for the problem.
    """
    import math

    def hours_needed(speed: int) -> int:
        return sum(math.ceil(p / speed) for p in piles)  # Hours at speed

    left, right = 1, max(piles)  # Speed range
    while left < right:  # Find minimum valid speed
        mid = (left + right) // 2
        if hours_needed(mid) <= h:  # mid is fast enough
            right = mid  # Try slower
        else:
            left = mid + 1  # Need faster
    return left


# Best solution alias — used when this file is run directly
min_eating_speed = min_eating_speed_binary

if __name__ == "__main__":
    print("Running BEST solution: min_eating_speed_binary\n")
    tests = [([3,6,7,11], 8, 4), ([30,11,23,4,20], 5, 30)]
    for piles, h, expected in tests:
        result = min_eating_speed(piles, h)
        status = "PASS" if result == expected else "FAIL"
        print(f"  piles={piles}, h={h} -> k={result}  [{status}]")
