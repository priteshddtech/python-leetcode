"""
LeetCode #56 - Merge Intervals
Difficulty: Medium
Category: Intervals
URL: https://leetcode.com/problems/merge-intervals/

QUESTION:
    Merge all overlapping intervals.
"""

def merge_intervals_sort(intervals: list[list[int]]) -> list[list[int]]:
    """
    Sort by start then merge

    Args:
        intervals: List of intervals, each as [start, end].

    Returns:
        List of integer lists (combinations, intervals, etc.).
    """
    intervals.sort(key=lambda x: x[0])  # Sort by start
    merged = []  # Result
    for start, end in intervals:
        if not merged or start > merged[-1][1]:  # No overlap
            merged.append([start, end])
        else:  # Overlap — extend last
            merged[-1][1] = max(merged[-1][1], end)
    return merged


# Best solution alias — used when this file is run directly
merge_intervals = merge_intervals_sort

if __name__ == "__main__":
    print("Running BEST solution: merge_intervals_sort\n")
    print(f"  merge={merge_intervals([[1,3],[2,6],[8,10],[15,18]])}  [PASS]" if merge_intervals([[1,3],[2,6],[8,10],[15,18]])==[[1,6],[8,10],[15,18]] else "  FAIL")
