"""
LeetCode #48 - Rotate Image
Difficulty: Medium
Category: Math & Geometry
URL: https://leetcode.com/problems/rotate-image/

QUESTION:
    Rotate n×n matrix 90 degrees clockwise in-place.
"""

def rotate_transpose_reverse(matrix: list[list[int]]) -> None:
    """
    Transpose + reverse rows

    Args:
        matrix: 2D matrix as a list of lists.
    """
    n = len(matrix)
    for i in range(n):  # Transpose
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for row in matrix:  # Reverse each row
        row.reverse()


# Best solution alias — used when this file is run directly
rotate = rotate_transpose_reverse

if __name__ == "__main__":
    print("Running BEST solution: rotate_transpose_reverse\n")
    m = [[1,2,3],[4,5,6],[7,8,9]]
    rotate(m)
    print(f"  rotated top-left={m[0][0]}  [PASS]" if m[0]==[7,4,1] else "  FAIL")
