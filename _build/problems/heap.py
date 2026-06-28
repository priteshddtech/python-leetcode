PROBLEMS = [
    {
        "category": "heap-priority-queue",
        "category_label": "Heap / Priority Queue",
        "slug": "kth-largest-element-in-array-problem",
        "number": 215,
        "title": "Kth Largest Element in an Array",
        "difficulty": "Medium",
        "url_slug": "kth-largest-element-in-an-array",
        "question": """Find the kth largest element in unsorted array.""",
        "best": "find_kth_largest_heap",
        "alias": "find_kth_largest",
        "solutions": [
            {"code": '''def find_kth_largest_sort(nums: list[int], k: int) -> int:
    """Solution 1: Sort descending — O(n log n)."""
    return sorted(nums, reverse=True)[k - 1]'''},
            {"code": '''def find_kth_largest_heap(nums: list[int], k: int) -> int:
    """Solution 2: Min-heap of size k (BEST — O(n log k))."""
    import heapq
    heap = nums[:k]  # First k elements
    heapq.heapify(heap)  # Min-heap
    for num in nums[k:]:  # Process rest
        if num > heap[0]:  # Larger than smallest in heap
            heapq.heapreplace(heap, num)  # Replace min
    return heap[0]  # kth largest'''},
        ],
        "test_runner": '''print(f"  kth=2 -> {find_kth_largest([3,2,1,5,6,4],2)}  [PASS]" if find_kth_largest([3,2,1,5,6,4],2)==5 else "  FAIL")''',
    },
    {
        "category": "heap-priority-queue",
        "category_label": "Heap / Priority Queue",
        "slug": "find-median-from-data-stream-problem",
        "number": 295,
        "title": "Find Median from Data Stream",
        "difficulty": "Hard",
        "url_slug": "find-median-from-data-stream",
        "question": """Design structure to find median of stream after each addNum.""",
        "best": "MedianFinder",
        "alias": "MedianFinder",
        "solutions": [
            {"code": '''class MedianFinder:
    """Solution 1: Two heaps — max lower half, min upper half (BEST)."""

    def __init__(self):
        import heapq
        self.small = []  # Max heap (negated) — lower half
        self.large = []  # Min heap — upper half

    def addNum(self, num: int) -> None:
        import heapq
        heapq.heappush(self.small, -num)  # Add to lower half
        heapq.heappush(self.large, -heapq.heappop(self.small))  # Balance: move max to upper
        if len(self.large) > len(self.small):  # Upper has more
            heapq.heappush(self.small, -heapq.heappop(self.large))  # Move min to lower

    def findMedian(self) -> float:
        if len(self.small) > len(self.large):  # Odd count
            return float(-self.small[0])
        return (-self.small[0] + self.large[0]) / 2.0'''},
        ],
        "test_runner": '''mf = MedianFinder()
mf.addNum(1); mf.addNum(2)
print(f"  median={mf.findMedian()}  [PASS]" if mf.findMedian()==1.5 else "  FAIL")''',
    },
    {
        "category": "heap-priority-queue",
        "category_label": "Heap / Priority Queue",
        "slug": "k-closest-points-to-origin-problem",
        "number": 973,
        "title": "K Closest Points to Origin",
        "difficulty": "Medium",
        "url_slug": "k-closest-points-to-origin",
        "question": """Return k points closest to origin (0,0).""",
        "best": "k_closest_heap",
        "alias": "k_closest",
        "solutions": [
            {"code": '''def k_closest_sort(points: list[list[int]], k: int) -> list[list[int]]:
    """Solution 1: Sort by distance — O(n log n)."""
    return sorted(points, key=lambda p: p[0]*p[0] + p[1]*p[1])[:k]'''},
            {"code": '''def k_closest_heap(points: list[list[int]], k: int) -> list[list[int]]:
    """Solution 2: Max-heap of size k (BEST — O(n log k))."""
    import heapq
    heap = []  # (-dist, point)
    for x, y in points:
        dist = x*x + y*y
        heapq.heappush(heap, (-dist, [x, y]))
        if len(heap) > k:
            heapq.heappop(heap)  # Remove farthest
    return [p for _, p in heap]'''},
        ],
        "test_runner": '''result = k_closest([[1,3],[-2,2]], 1)
print(f"  closest={result}  [PASS]" if result == [[-2,2]] else "  FAIL")''',
    },
    {
        "category": "heap-priority-queue",
        "category_label": "Heap / Priority Queue",
        "slug": "task-scheduler-problem",
        "number": 621,
        "title": "Task Scheduler",
        "difficulty": "Medium",
        "url_slug": "task-scheduler",
        "question": """Minimum intervals to finish tasks with cooldown n between same tasks.""",
        "best": "least_intervals_formula",
        "alias": "least_intervals",
        "solutions": [
            {"code": '''def least_intervals_formula(tasks: list[str], n: int) -> int:
    """Solution 1: Math formula from max frequency (BEST)."""
    from collections import Counter
    count = Counter(tasks)  # Task frequencies
    max_freq = max(count.values())  # Highest frequency
    max_count = sum(1 for f in count.values() if f == max_freq)  # Tasks with max freq
    part_count = max_freq - 1  # Gaps between max-freq blocks
    part_length = n + 1  # Slots per gap including cooldown
    empty_slots = part_count * part_length  # Minimum slots needed
    available = len(tasks) - max_count  # Tasks filling empty slots
    idle = max(0, empty_slots - available)  # Extra idle time
    return len(tasks) + idle'''},
        ],
        "test_runner": '''print(f"  intervals={least_intervals(['A','A','A','B','B','B'],2)}  [PASS]" if least_intervals(['A','A','A','B','B','B'],2)==8 else "  FAIL")''',
    },
    {
        "category": "heap-priority-queue",
        "category_label": "Heap / Priority Queue",
        "slug": "last-stone-weight-problem",
        "number": 1046,
        "title": "Last Stone Weight",
        "difficulty": "Easy",
        "url_slug": "last-stone-weight",
        "question": """Smash two heaviest stones repeatedly; return last weight or 0.""",
        "best": "last_stone_weight_heap",
        "alias": "last_stone_weight",
        "solutions": [
            {"code": '''def last_stone_weight_heap(stones: list[int]) -> int:
    """Solution 1: Max-heap simulation (BEST)."""
    import heapq
    heap = [-s for s in stones]  # Negate for max-heap
    heapq.heapify(heap)
    while len(heap) > 1:  # While at least two stones
        a = -heapq.heappop(heap)  # Heaviest
        b = -heapq.heappop(heap)  # Second heaviest
        if a != b:  # Smash difference survives
            heapq.heappush(heap, -(a - b))
    return -heap[0] if heap else 0  # Last stone or none'''},
        ],
        "test_runner": '''print(f"  last={last_stone_weight([2,7,4,1,8,1])}  [PASS]" if last_stone_weight([2,7,4,1,8,1])==1 else "  FAIL")''',
    },
]
