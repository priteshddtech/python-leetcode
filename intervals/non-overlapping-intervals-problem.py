"""
LeetCode #435 - Non-overlapping Intervals
Difficulty: Medium
Category: Intervals
URL: https://leetcode.com/problems/non-overlapping-intervals/

QUESTION:
    Minimum intervals to remove to make rest non-overlapping.
"""

def erase_overlap_intervals_greedy(intervals: list[list[int]]) -> int:
    """
    Greedy by earliest end

    Args:
        intervals: List of intervals, each as [start, end].

    Returns:
        Integer result for the problem.
    """
    intervals.sort(key=lambda x: x[1])  # Sort by end time
    count = 0  # Removals
    prev_end = float("-inf")  # Last kept interval end
    for start, end in intervals:
        if start >= prev_end:  # No overlap with kept
            prev_end = end  # Keep this interval
        else:  # Overlap — remove current (greedy keep shorter end)
            count += 1
    return count


# Best solution alias — used when this file is run directly
erase_overlap_intervals = erase_overlap_intervals_greedy

if __name__ == "__main__":
    print("Running BEST solution: erase_overlap_intervals_greedy\n")
    print(f"  remove={erase_overlap_intervals([[1,2],[2,3],[3,4],[1,3]])}  [PASS]" if erase_overlap_intervals([[1,2],[2,3],[3,4],[1,3]])==1 else "  FAIL")
