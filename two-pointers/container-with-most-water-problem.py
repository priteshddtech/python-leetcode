"""
LeetCode #11 - Container With Most Water
Difficulty: Medium
Category: Two Pointers
URL: https://leetcode.com/problems/container-with-most-water/

QUESTION:
    Find two lines that together with the x-axis form a container holding the most water.
"""

def max_area_brute(height: list[int]) -> int:
    """
    Check all pairs

    Complexity: O(n²)

    Args:
        height: List of bar heights or elevation values.

    Returns:
        Integer result for the problem.
    """
    best = 0
    for i in range(len(height)):
        for j in range(i + 1, len(height)):
            best = max(best, min(height[i], height[j]) * (j - i))
    return best

def max_area_two_pointers(height: list[int]) -> int:
    """
    Two pointers

    Complexity: O(n)

    Args:
        height: List of bar heights or elevation values.

    Returns:
        Integer result for the problem.
    """
    left, right = 0, len(height) - 1  # Widest container
    best = 0  # Max water
    while left < right:  # Shrink window
        best = max(best, min(height[left], height[right]) * (right - left))  # Area
        if height[left] < height[right]:  # Move shorter line
            left += 1
        else:
            right -= 1
    return best


# Best solution alias — used when this file is run directly
max_area = max_area_two_pointers

if __name__ == "__main__":
    print("Running BEST solution: max_area_two_pointers\n")
    tests = [([1,8,6,2,5,4,8,3,7], 49), ([1,1], 1)]
    for h, expected in tests:
        result = max_area(h)
        status = "PASS" if result == expected else "FAIL"
        print(f"  height={h} -> {result}  [{status}]")
