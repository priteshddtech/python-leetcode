PROBLEMS = [
    {
        "category": "intervals",
        "category_label": "Intervals",
        "slug": "insert-interval-problem",
        "number": 57,
        "title": "Insert Interval",
        "difficulty": "Medium",
        "url_slug": "insert-interval",
        "question": """Insert newInterval into sorted non-overlapping intervals.""",
        "best": "insert_interval_linear",
        "alias": "insert_interval",
        "solutions": [
            {"code": '''def insert_interval_linear(intervals: list[list[int]], newInterval: list[int]) -> list[list[int]]:
    """Solution 1: Single pass merge (BEST)."""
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
    return result'''},
        ],
        "test_runner": '''print(f"  insert={insert_interval([[1,3],[6,9]],[2,5])}  [PASS]" if insert_interval([[1,3],[6,9]],[2,5])==[[1,5],[6,9]] else "  FAIL")''',
    },
    {
        "category": "intervals",
        "category_label": "Intervals",
        "slug": "merge-intervals-problem",
        "number": 56,
        "title": "Merge Intervals",
        "difficulty": "Medium",
        "url_slug": "merge-intervals",
        "question": """Merge all overlapping intervals.""",
        "best": "merge_intervals_sort",
        "alias": "merge_intervals",
        "solutions": [
            {"code": '''def merge_intervals_sort(intervals: list[list[int]]) -> list[list[int]]:
    """Solution 1: Sort by start then merge (BEST)."""
    intervals.sort(key=lambda x: x[0])  # Sort by start
    merged = []  # Result
    for start, end in intervals:
        if not merged or start > merged[-1][1]:  # No overlap
            merged.append([start, end])
        else:  # Overlap — extend last
            merged[-1][1] = max(merged[-1][1], end)
    return merged'''},
        ],
        "test_runner": '''print(f"  merge={merge_intervals([[1,3],[2,6],[8,10],[15,18]])}  [PASS]" if merge_intervals([[1,3],[2,6],[8,10],[15,18]])==[[1,6],[8,10],[15,18]] else "  FAIL")''',
    },
    {
        "category": "intervals",
        "category_label": "Intervals",
        "slug": "non-overlapping-intervals-problem",
        "number": 435,
        "title": "Non-overlapping Intervals",
        "difficulty": "Medium",
        "url_slug": "non-overlapping-intervals",
        "question": """Minimum intervals to remove to make rest non-overlapping.""",
        "best": "erase_overlap_intervals_greedy",
        "alias": "erase_overlap_intervals",
        "solutions": [
            {"code": '''def erase_overlap_intervals_greedy(intervals: list[list[int]]) -> int:
    """Solution 1: Greedy by earliest end (BEST)."""
    intervals.sort(key=lambda x: x[1])  # Sort by end time
    count = 0  # Removals
    prev_end = float("-inf")  # Last kept interval end
    for start, end in intervals:
        if start >= prev_end:  # No overlap with kept
            prev_end = end  # Keep this interval
        else:  # Overlap — remove current (greedy keep shorter end)
            count += 1
    return count'''},
        ],
        "test_runner": '''print(f"  remove={erase_overlap_intervals([[1,2],[2,3],[3,4],[1,3]])}  [PASS]" if erase_overlap_intervals([[1,2],[2,3],[3,4],[1,3]])==1 else "  FAIL")''',
    },
    {
        "category": "intervals",
        "category_label": "Intervals",
        "slug": "meeting-rooms-problem",
        "number": 252,
        "title": "Meeting Rooms",
        "difficulty": "Easy",
        "url_slug": "meeting-rooms",
        "question": """Return true if person can attend all meetings.""",
        "best": "can_attend_meetings",
        "alias": "can_attend_meetings",
        "solutions": [
            {"code": '''def can_attend_meetings(intervals: list[list[int]]) -> bool:
    """Solution 1: Sort and check overlap (BEST)."""
    intervals.sort(key=lambda x: x[0])  # By start time
    for i in range(1, len(intervals)):
        if intervals[i][0] < intervals[i-1][1]:  # Overlap
            return False
    return True'''},
        ],
        "test_runner": '''print(f"  attend={can_attend_meetings([[0,30],[5,10],[15,20]])}  [PASS]" if not can_attend_meetings([[0,30],[5,10],[15,20]]) else "  FAIL")''',
    },
    {
        "category": "intervals",
        "category_label": "Intervals",
        "slug": "meeting-rooms-ii-problem",
        "number": 253,
        "title": "Meeting Rooms II",
        "difficulty": "Medium",
        "url_slug": "meeting-rooms-ii",
        "question": """Minimum conference rooms required.""",
        "best": "min_meeting_rooms_heap",
        "alias": "min_meeting_rooms",
        "solutions": [
            {"code": '''def min_meeting_rooms_heap(intervals: list[list[int]]) -> int:
    """Solution 1: Min-heap of end times (BEST)."""
    import heapq
    intervals.sort(key=lambda x: x[0])  # Sort by start
    heap = []  # End times of ongoing meetings
    for start, end in intervals:
        if heap and heap[0] <= start:  # Room freed in time
            heapq.heappop(heap)
        heapq.heappush(heap, end)  # Use room until end
    return len(heap)  # Rooms in use'''},
        ],
        "test_runner": '''print(f"  rooms={min_meeting_rooms([[0,30],[5,10],[15,20]])}  [PASS]" if min_meeting_rooms([[0,30],[5,10],[15,20]])==2 else "  FAIL")''',
    },
]
