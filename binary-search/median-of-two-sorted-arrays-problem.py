"""
LeetCode #4 - Median of Two Sorted Arrays
Difficulty: Hard
Category: Binary Search
URL: https://leetcode.com/problems/median-of-two-sorted-arrays/

QUESTION:
    Find median of two sorted arrays in O(log(m+n)).
"""

def find_median_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:
    """
    Binary search on smaller partition

    Args:
        nums1: Nums1 (list[int]).
        nums2: Nums2 (list[int]).

    Returns:
        Floating-point numeric result.
    """
    A, B = nums1, nums2
    if len(A) > len(B):  # A is smaller for binary search
        A, B = B, A
    total = len(A) + len(B)
    half = total // 2  # Left partition size
    left, right = 0, len(A)  # Cut in A
    while True:
        i = (left + right) // 2  # A left count
        j = half - i  # B left count
        Aleft = A[i - 1] if i > 0 else float("-inf")
        Aright = A[i] if i < len(A) else float("inf")
        Bleft = B[j - 1] if j > 0 else float("-inf")
        Bright = B[j] if j < len(B) else float("inf")
        if Aleft <= Bright and Bleft <= Aright:  # Valid partition
            if total % 2:  # Odd length
                return float(min(Aright, Bright))
            return (max(Aleft, Bleft) + min(Aright, Bright)) / 2.0
        if Aleft > Bright:  # Too many from A on left
            right = i - 1
        else:
            left = i + 1


# Best solution alias — used when this file is run directly
find_median_sorted_arrays = find_median_sorted_arrays

if __name__ == "__main__":
    print("Running BEST solution: find_median_sorted_arrays\n")
    tests = [([1,3], [2], 2.0), ([1,2], [3,4], 2.5)]
    for a, b, expected in tests:
        result = find_median_sorted_arrays(a, b)
        status = "PASS" if result == expected else "FAIL"
        print(f"  median={result}  [{status}]")
