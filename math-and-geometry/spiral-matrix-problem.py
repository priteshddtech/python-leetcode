"""
LeetCode #54 - Spiral Matrix
Difficulty: Medium
Category: Math & Geometry
URL: https://leetcode.com/problems/spiral-matrix/

QUESTION:
    Return all matrix elements in spiral order.
"""

def spiral_order_bounds(matrix: list[list[int]]) -> list[int]:
    """
    Shrink bounds each lap

    Args:
        matrix: 2D matrix as a list of lists.

    Returns:
        List of integers matching the problem output.
    """
    result = []  # Spiral output
    top, bottom = 0, len(matrix) - 1  # Row bounds
    left, right = 0, len(matrix[0]) - 1  # Col bounds
    while top <= bottom and left <= right:  # While region exists
        for c in range(left, right + 1):  # Top row left→right
            result.append(matrix[top][c])
        top += 1
        for r in range(top, bottom + 1):  # Right col top→bottom
            result.append(matrix[r][right])
        right -= 1
        if top <= bottom:  # Bottom row right→left
            for c in range(right, left - 1, -1):
                result.append(matrix[bottom][c])
            bottom -= 1
        if left <= right:  # Left col bottom→top
            for r in range(bottom, top - 1, -1):
                result.append(matrix[r][left])
            left += 1
    return result


# Best solution alias — used when this file is run directly
spiral_order = spiral_order_bounds

if __name__ == "__main__":
    print("Running BEST solution: spiral_order_bounds\n")
    print(f"  spiral={spiral_order([[1,2,3],[4,5,6],[7,8,9]])}  [PASS]" if spiral_order([[1,2,3],[4,5,6],[7,8,9]])==[1,2,3,6,9,8,7,4,5] else "  FAIL")
