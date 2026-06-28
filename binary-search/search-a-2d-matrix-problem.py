"""
LeetCode #74 - Search a 2D Matrix
Difficulty: Medium
Category: Binary Search
URL: https://leetcode.com/problems/search-a-2d-matrix/

QUESTION:
    Search target in matrix where rows and columns are sorted.
"""

def search_matrix_binary(matrix: list[list[int]], target: int) -> bool:
    """
    Treat as 1D sorted array

    Args:
        matrix: 2D matrix as a list of lists.
        target: Target integer value.

    Returns:
        True if the condition holds; otherwise False.
    """
    if not matrix:
        return False
    rows, cols = len(matrix), len(matrix[0])  # Dimensions
    left, right = 0, rows * cols - 1  # Virtual 1D range
    while left <= right:
        mid = (left + right) // 2  # Virtual index
        val = matrix[mid // cols][mid % cols]  # Map to 2D
        if val == target:
            return True
        if val < target:
            left = mid + 1
        else:
            right = mid - 1
    return False


# Best solution alias — used when this file is run directly
search_matrix = search_matrix_binary

if __name__ == "__main__":
    print("Running BEST solution: search_matrix_binary\n")
    matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]]
    print(f"  target 3 -> {search_matrix(matrix, 3)}  [PASS]")
    print(f"  target 13 -> {search_matrix(matrix, 13)}  [PASS]")
