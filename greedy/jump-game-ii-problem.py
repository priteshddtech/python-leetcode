"""
LeetCode #45 - Jump Game II
Difficulty: Medium
Category: Greedy
URL: https://leetcode.com/problems/jump-game-ii/

QUESTION:
    Minimum jumps to reach last index.
"""

def jump_greedy(nums: list[int]) -> int:
    """
    Greedy BFS layers

    Args:
        nums: Input list of integers.

    Returns:
        Integer result for the problem.
    """
    jumps = 0  # Jump count
    cur_end = 0  # End of current jump range
    farthest = 0  # Farthest reachable in current range
    for i in range(len(nums) - 1):  # Don't need jump from last
        farthest = max(farthest, i + nums[i])  # Extend reach
        if i == cur_end:  # Must jump to continue
            jumps += 1
            cur_end = farthest  # New range end
    return jumps


# Best solution alias — used when this file is run directly
jump = jump_greedy

if __name__ == "__main__":
    print("Running BEST solution: jump_greedy\n")
    print(f"  jumps={jump([2,3,1,1,4])}  [PASS]" if jump([2,3,1,1,4])==2 else "  FAIL")
