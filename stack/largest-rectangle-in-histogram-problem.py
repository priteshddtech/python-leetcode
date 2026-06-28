"""
LeetCode #84 - Largest Rectangle in Histogram
Difficulty: Hard
Category: Stack
URL: https://leetcode.com/problems/largest-rectangle-in-histogram/

QUESTION:
    Return the area of the largest rectangle in the histogram.
"""

def largest_rectangle_stack(heights: list[int]) -> int:
    """
    Monotonic increasing stack

    Complexity: O(n)

    Args:
        heights: List of histogram bar heights.

    Returns:
        Integer result for the problem.
    """
    stack = []  # Bar indices with increasing heights
    best = 0  # Max area
    heights = heights + [0]  # Sentinel to flush stack
    for i, h in enumerate(heights):  # Each bar + sentinel
        while stack and heights[stack[-1]] > h:  # Current bar is shorter
            idx = stack.pop()  # Pop taller bar
            width = i if not stack else i - stack[-1] - 1  # Span width
            best = max(best, heights[idx] * width)  # Area using popped height
        stack.append(i)  # Push current index
    return best


# Best solution alias — used when this file is run directly
largest_rectangle_area = largest_rectangle_stack

if __name__ == "__main__":
    print("Running BEST solution: largest_rectangle_stack\n")
    tests = [([2,1,5,6,2,3], 10), ([2,4], 4)]
    for h, expected in tests:
        result = largest_rectangle_area(h)
        status = "PASS" if result == expected else "FAIL"
        print(f"  heights={h} -> {result}  [{status}]")
