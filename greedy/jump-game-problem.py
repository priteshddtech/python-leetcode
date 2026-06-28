"""
LeetCode #55 - Jump Game
Difficulty: Medium
Category: Greedy
URL: https://leetcode.com/problems/jump-game/

QUESTION:
    Return true if you can reach last index starting at 0.
"""

def can_jump_greedy(nums: list[int]) -> bool:
    """
    Track farthest reachable

    Complexity: O(n)

    Args:
        nums: Input list of integers.

    Returns:
        True if the condition holds; otherwise False.
    """
    goal = len(nums) - 1  # Target index
    for i in range(len(nums) - 1, -1, -1):  # Work backward
        if i + nums[i] >= goal:  # Can reach goal from i
            goal = i  # New goal to reach
    return goal == 0  # Can reach from start


# Best solution alias — used when this file is run directly
can_jump = can_jump_greedy

if __name__ == "__main__":
    print("Running BEST solution: can_jump_greedy\n")
    print(f"  jump={can_jump([2,3,1,1,4])}  [PASS]" if can_jump([2,3,1,1,4]) else "  FAIL")
