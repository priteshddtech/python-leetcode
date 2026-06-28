"""
LeetCode #57 - Insert Interval
Difficulty: Medium
Category: Intervals
URL: https://leetcode.com/problems/insert-interval/

QUESTION:
    Insert newInterval into sorted non-overlapping intervals.
"""

def insert_interval_linear(intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
    """
    Single pass merge

    Args:
        intervals: List of intervals, each as [start, end].
        newInterval: New interval [start, end] to insert.

    Returns:
        List of integer lists (combinations, intervals, etc.).
    """
    result = []  # Output intervals
    i = 0
    n = len(intervals)
    while i < n and intervals[i][1] < newInterval[0]:  # Before new
        result.append(intervals[i])
        i += 1
    while i < n and intervals[i][0] <= newInterval[1]:  # Overlap — merge
        newInterval[0] = min(newInterval[0], intervals[i][0])
        newInterval[1] = max(newInterval[1], intervals[i][1])
        i += 1
    result.append(newInterval)  # Merged interval
    while i < n:  # After new
        result.append(intervals[i])
        i += 1
    return result


# Best solution alias — used when this file is run directly
insert_interval = insert_interval_linear

if __name__ == "__main__":
    print("Running BEST solution: insert_interval_linear\n")
    print(f"  insert={insert_interval([[1,3],[6,9]],[2,5])}  [PASS]" if insert_interval([[1,3],[6,9]],[2,5])==[[1,5],[6,9]] else "  FAIL")
