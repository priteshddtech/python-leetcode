"""
LeetCode #252 - Meeting Rooms
Difficulty: Easy
Category: Intervals
URL: https://leetcode.com/problems/meeting-rooms/

QUESTION:
    Return true if person can attend all meetings.
"""

def can_attend_meetings(intervals: list[list[int]]) -> bool:
    """
    Sort and check overlap

    Args:
        intervals: List of intervals, each as [start, end].

    Returns:
        True if the condition holds; otherwise False.
    """
    intervals.sort(key=lambda x: x[0])  # By start time
    for i in range(1, len(intervals)):
        if intervals[i][0] < intervals[i-1][1]:  # Overlap
            return False
    return True


# Best solution alias — used when this file is run directly
can_attend_meetings = can_attend_meetings

if __name__ == "__main__":
    print("Running BEST solution: can_attend_meetings\n")
    print(f"  attend={can_attend_meetings([[0,30],[5,10],[15,20]])}  [PASS]" if not can_attend_meetings([[0,30],[5,10],[15,20]]) else "  FAIL")
