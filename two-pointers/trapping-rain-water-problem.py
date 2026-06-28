"""
LeetCode #42 - Trapping Rain Water
Difficulty: Hard
Category: Two Pointers
URL: https://leetcode.com/problems/trapping-rain-water/

QUESTION:
    Compute how much water can be trapped after raining on elevation map.
"""

def trap_prefix_suffix(height: list[int]) -> int:
    """
    Precompute max left/right

    Complexity: O(n)

    Args:
        height: List of bar heights or elevation values.

    Returns:
        Integer result for the problem.
    """
    n = len(height)
    if n == 0:
        return 0
    left_max = [0] * n  # Max height to the left
    right_max = [0] * n  # Max height to the right
    left_max[0] = height[0]
    for i in range(1, n):
        left_max[i] = max(left_max[i - 1], height[i])
    right_max[-1] = height[-1]
    for i in range(n - 2, -1, -1):
        right_max[i] = max(right_max[i + 1], height[i])
    water = 0
    for i in range(n):
        water += min(left_max[i], right_max[i]) - height[i]  # Trapped at i
    return water

def trap_two_pointers(height: list[int]) -> int:
    """
    Two pointers

    Complexity: O(1)

    Args:
        height: List of bar heights or elevation values.

    Returns:
        Integer result for the problem.
    """
    left, right = 0, len(height) - 1  # Window edges
    left_max = right_max = 0  # Max seen from each side
    water = 0  # Total trapped
    while left < right:  # Process shorter side
        if height[left] < height[right]:  # Left is bottleneck
            left_max = max(left_max, height[left])  # Update left max
            water += left_max - height[left]  # Water at left
            left += 1
        else:  # Right is bottleneck
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    return water


# Best solution alias — used when this file is run directly
trap = trap_two_pointers

if __name__ == "__main__":
    print("Running BEST solution: trap_two_pointers\n")
    tests = [([0,1,0,2,1,0,1,3,2,1,2,1], 6), ([4,2,0,3,2,5], 9)]
    for h, expected in tests:
        result = trap(h)
        status = "PASS" if result == expected else "FAIL"
        print(f"  height={h} -> {result}  [{status}]")
