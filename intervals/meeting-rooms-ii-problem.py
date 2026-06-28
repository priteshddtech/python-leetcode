"""
LeetCode #253 - Meeting Rooms II
Difficulty: Medium
Category: Intervals
URL: https://leetcode.com/problems/meeting-rooms-ii/

QUESTION:
    Minimum conference rooms required.
"""

def min_meeting_rooms_heap(intervals: list[list[int]]) -> int:
    """
    Min-heap of end times

    Args:
        intervals: List of intervals, each as [start, end].

    Returns:
        Integer result for the problem.
    """
    import heapq
    intervals.sort(key=lambda x: x[0])  # Sort by start
    heap = []  # End times of ongoing meetings
    for start, end in intervals:
        if heap and heap[0] <= start:  # Room freed in time
            heapq.heappop(heap)
        heapq.heappush(heap, end)  # Use room until end
    return len(heap)  # Rooms in use


# Best solution alias — used when this file is run directly
min_meeting_rooms = min_meeting_rooms_heap

if __name__ == "__main__":
    print("Running BEST solution: min_meeting_rooms_heap\n")
    print(f"  rooms={min_meeting_rooms([[0,30],[5,10],[15,20]])}  [PASS]" if min_meeting_rooms([[0,30],[5,10],[15,20]])==2 else "  FAIL")
