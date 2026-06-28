"""
LeetCode #73 - Set Matrix Zeroes
Difficulty: Medium
Category: Math & Geometry
URL: https://leetcode.com/problems/set-matrix-zeroes/

QUESTION:
    If element is 0, set entire row and column to 0 in-place.
"""

def set_zeroes_markers(matrix: list[list[int]]) -> None:
    """
    Use first row/col as markers

    Complexity: O(1)

    Args:
        matrix: 2D matrix as a list of lists.
    """
    rows, cols = len(matrix), len(matrix[0])
    first_row_zero = any(matrix[0][c] == 0 for c in range(cols))  # Row 0 has zero
    first_col_zero = any(matrix[r][0] == 0 for r in range(rows))  # Col 0 has zero
    for r in range(1, rows):  # Mark rows/cols using row0/col0
        for c in range(1, cols):
            if matrix[r][c] == 0:
                matrix[r][0] = matrix[0][c] = 0
    for r in range(1, rows):  # Zero cells from markers
        for c in range(1, cols):
            if matrix[r][0] == 0 or matrix[0][c] == 0:
                matrix[r][c] = 0
    if first_row_zero:  # Zero first row last
        for c in range(cols):
            matrix[0][c] = 0
    if first_col_zero:  # Zero first col last
        for r in range(rows):
            matrix[r][0] = 0


# Best solution alias — used when this file is run directly
set_zeroes = set_zeroes_markers

if __name__ == "__main__":
    print("Running BEST solution: set_zeroes_markers\n")
    m = [[1,1,1],[1,0,1],[1,1,1]]
    set_zeroes(m)
    print(f"  zeroed={m[1]}  [PASS]" if m[1]==[0,0,0] else "  FAIL")
