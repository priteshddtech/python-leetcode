"""
LeetCode #1899 - Merge Triplets to Form Target Triplet
Difficulty: Medium
Category: Greedy
URL: https://leetcode.com/problems/merge-triplets-to-form-target-triplet/

QUESTION:
    Can we pick triplets (max per position) to equal target?
"""

def merge_triplets_greedy(triplets: list[list[int]], target: list[int]) -> bool:
    """
    Collect good triplets greedily

    Args:
        triplets: List of integer triplets.
        target: Target integer value.

    Returns:
        True if the condition holds; otherwise False.
    """
    good = [False, False, False]  # Each target coord satisfied
    for a, b, c in triplets:  # Each triplet
        if a > target[0] or b > target[1] or c > target[2]:  # Exceeds target
            continue
        if a == target[0]:
            good[0] = True
        if b == target[1]:
            good[1] = True
        if c == target[2]:
            good[2] = True
    return all(good)  # All coordinates matched


# Best solution alias — used when this file is run directly
merge_triplets = merge_triplets_greedy

if __name__ == "__main__":
    print("Running BEST solution: merge_triplets_greedy\n")
    print(f"  merge={merge_triplets([[2,5,3],[1,8,4],[1,7,5]],[2,7,5])}  [PASS]" if merge_triplets([[2,5,3],[1,8,4],[1,7,5]],[2,7,5]) else "  FAIL")
