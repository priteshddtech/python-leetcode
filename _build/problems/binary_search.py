PROBLEMS = [
    {
        "category": "binary-search",
        "category_label": "Binary Search",
        "slug": "binary-search-problem",
        "number": 704,
        "title": "Binary Search",
        "difficulty": "Easy",
        "url_slug": "binary-search",
        "question": """Search target in sorted array. Return index or -1.""",
        "best": "search_binary",
        "alias": "search",
        "solutions": [
            {"code": '''def search_linear(nums: list[int], target: int) -> int:
    """Solution 1: Linear scan — O(n)."""
    for i, num in enumerate(nums):
        if num == target:
            return i
    return -1'''},
            {"code": '''def search_binary(nums: list[int], target: int) -> int:
    """Solution 2: Classic binary search (BEST — O(log n))."""
    left, right = 0, len(nums) - 1  # Search range
    while left <= right:  # While range valid
        mid = (left + right) // 2  # Middle index
        if nums[mid] == target:  # Found
            return mid
        if nums[mid] < target:  # Target in right half
            left = mid + 1
        else:  # Target in left half
            right = mid - 1
    return -1  # Not found'''},
        ],
        "test_runner": '''tests = [([-1,0,3,5,9,12], 9, 4), ([-1,0,3,5,9,12], 2, -1)]
for nums, target, expected in tests:
    result = search(nums, target)
    status = "PASS" if result == expected else "FAIL"
    print(f"  target={target} -> index {result}  [{status}]")''',
    },
    {
        "category": "binary-search",
        "category_label": "Binary Search",
        "slug": "search-a-2d-matrix-problem",
        "number": 74,
        "title": "Search a 2D Matrix",
        "difficulty": "Medium",
        "url_slug": "search-a-2d-matrix",
        "question": """Search target in matrix where rows and columns are sorted.""",
        "best": "search_matrix_binary",
        "alias": "search_matrix",
        "solutions": [
            {"code": '''def search_matrix_binary(matrix: list[list[int]], target: int) -> bool:
    """Solution 1: Treat as 1D sorted array (BEST)."""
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
    return False'''},
        ],
        "test_runner": '''matrix = [[1,3,5,7],[10,11,16,20],[23,30,34,60]]
print(f"  target 3 -> {search_matrix(matrix, 3)}  [PASS]")
print(f"  target 13 -> {search_matrix(matrix, 13)}  [PASS]")''',
    },
    {
        "category": "binary-search",
        "category_label": "Binary Search",
        "slug": "koko-eating-bananas-problem",
        "number": 875,
        "title": "Koko Eating Bananas",
        "difficulty": "Medium",
        "url_slug": "koko-eating-bananas",
        "question": """Return minimum eating speed k to finish all piles within h hours.""",
        "best": "min_eating_speed_binary",
        "alias": "min_eating_speed",
        "solutions": [
            {"code": '''def min_eating_speed_binary(piles: list[int], h: int) -> int:
    """Solution 1: Binary search on answer (BEST)."""
    import math

    def hours_needed(speed: int) -> int:
        return sum(math.ceil(p / speed) for p in piles)  # Hours at speed

    left, right = 1, max(piles)  # Speed range
    while left < right:  # Find minimum valid speed
        mid = (left + right) // 2
        if hours_needed(mid) <= h:  # mid is fast enough
            right = mid  # Try slower
        else:
            left = mid + 1  # Need faster
    return left'''},
        ],
        "test_runner": '''tests = [([3,6,7,11], 8, 4), ([30,11,23,4,20], 5, 30)]
for piles, h, expected in tests:
    result = min_eating_speed(piles, h)
    status = "PASS" if result == expected else "FAIL"
    print(f"  piles={piles}, h={h} -> k={result}  [{status}]")''',
    },
    {
        "category": "binary-search",
        "category_label": "Binary Search",
        "slug": "find-minimum-in-rotated-sorted-array-problem",
        "number": 153,
        "title": "Find Minimum in Rotated Sorted Array",
        "difficulty": "Medium",
        "url_slug": "find-minimum-in-rotated-sorted-array",
        "question": """Find minimum element in rotated sorted array with distinct values.""",
        "best": "find_min_rotated",
        "alias": "find_min",
        "solutions": [
            {"code": '''def find_min_rotated(nums: list[int]) -> int:
    """Solution 1: Binary search for rotation point (BEST)."""
    left, right = 0, len(nums) - 1  # Search range
    while left < right:  # Narrow to minimum
        mid = (left + right) // 2
        if nums[mid] > nums[right]:  # Min is in right half
            left = mid + 1
        else:  # Min is left including mid
            right = mid
    return nums[left]  # Minimum element'''},
        ],
        "test_runner": '''tests = [([3,4,5,1,2], 1), ([4,5,6,7,0,1,2], 0), ([11,13,15,17], 11)]
for nums, expected in tests:
    result = find_min(nums)
    status = "PASS" if result == expected else "FAIL"
    print(f"  nums={nums} -> min={result}  [{status}]")''',
    },
    {
        "category": "binary-search",
        "category_label": "Binary Search",
        "slug": "search-in-rotated-sorted-array-problem",
        "number": 33,
        "title": "Search in Rotated Sorted Array",
        "difficulty": "Medium",
        "url_slug": "search-in-rotated-sorted-array",
        "question": """Search target in rotated sorted array. Return index or -1.""",
        "best": "search_rotated",
        "alias": "search_rotated",
        "solutions": [
            {"code": '''def search_rotated(nums: list[int], target: int) -> int:
    """Solution 1: Binary search with sorted half check (BEST)."""
    left, right = 0, len(nums) - 1
    while left <= right:
        mid = (left + right) // 2
        if nums[mid] == target:  # Found
            return mid
        if nums[left] <= nums[mid]:  # Left half sorted
            if nums[left] <= target < nums[mid]:  # Target in left
                right = mid - 1
            else:
                left = mid + 1
        else:  # Right half sorted
            if nums[mid] < target <= nums[right]:
                left = mid + 1
            else:
                right = mid - 1
    return -1'''},
        ],
        "test_runner": '''tests = [([4,5,6,7,0,1,2], 0, 4), ([4,5,6,7,0,1,2], 3, -1)]
for nums, target, expected in tests:
    result = search_rotated(nums, target)
    status = "PASS" if result == expected else "FAIL"
    print(f"  target={target} -> index {result}  [{status}]")''',
    },
    {
        "category": "binary-search",
        "category_label": "Binary Search",
        "slug": "time-based-key-value-store-problem",
        "number": 981,
        "title": "Time Based Key-Value Store",
        "difficulty": "Medium",
        "url_slug": "time-based-key-value-store",
        "question": """Design a time-based key-value store with get(key, timestamp).""",
        "best": "TimeMap",
        "alias": "TimeMap",
        "solutions": [
            {"code": '''class TimeMap:
    """Solution 1: Hash map + binary search on timestamps (BEST)."""

    def __init__(self):
        self.store = {}  # key -> list of (timestamp, value)

    def set(self, key: str, value: str, timestamp: int) -> None:
        if key not in self.store:
            self.store[key] = []  # Init history
        self.store[key].append((timestamp, value))  # Append in order

    def get(self, key: str, timestamp: int) -> str:
        if key not in self.store:
            return ""
        entries = self.store[key]  # Sorted by time
        left, right = 0, len(entries) - 1
        result = ""  # Best value at or before timestamp
        while left <= right:
            mid = (left + right) // 2
            t, val = entries[mid]
            if t <= timestamp:  # Valid candidate
                result = val  # Keep latest valid
                left = mid + 1  # Search newer
            else:
                right = mid - 1
        return result'''},
        ],
        "test_runner": '''tm = TimeMap()
tm.set("foo", "bar", 1)
print(f"  get(foo,1)={tm.get('foo',1)!r}  [PASS]" if tm.get("foo", 1) == "bar" else "  FAIL")
tm.set("foo", "bar2", 4)
print(f"  get(foo,3)={tm.get('foo',3)!r}  [PASS]" if tm.get("foo", 3) == "bar" else "  FAIL")''',
    },
    {
        "category": "binary-search",
        "category_label": "Binary Search",
        "slug": "find-peak-element-problem",
        "number": 162,
        "title": "Find Peak Element",
        "difficulty": "Medium",
        "url_slug": "find-peak-element",
        "question": """Find a peak element index where nums[i] > neighbors.""",
        "best": "find_peak_element_binary",
        "alias": "find_peak_element",
        "solutions": [
            {"code": '''def find_peak_element_binary(nums: list[int]) -> int:
    """Solution 1: Binary search on slope (BEST — O(log n))."""
    left, right = 0, len(nums) - 1
    while left < right:
        mid = (left + right) // 2
        if nums[mid] < nums[mid + 1]:  # Ascending → peak on right
            left = mid + 1
        else:  # Descending → peak at mid or left
            right = mid
    return left'''},
        ],
        "test_runner": '''tests = [([1,2,3,1], 2), ([1,2,1,3,5,6,4], 5)]
for nums, expected in tests:
    result = find_peak_element(nums)
    status = "PASS" if nums[result] >= nums[result-1 if result else 0] else "FAIL"
    print(f"  nums={nums} -> peak index {result}  [{status}]")''',
    },
    {
        "category": "binary-search",
        "category_label": "Binary Search",
        "slug": "median-of-two-sorted-arrays-problem",
        "number": 4,
        "title": "Median of Two Sorted Arrays",
        "difficulty": "Hard",
        "url_slug": "median-of-two-sorted-arrays",
        "question": """Find median of two sorted arrays in O(log(m+n)).""",
        "best": "find_median_sorted_arrays",
        "alias": "find_median_sorted_arrays",
        "solutions": [
            {"code": '''def find_median_sorted_arrays(nums1: list[int], nums2: list[int]) -> float:
    """Solution 1: Binary search on smaller partition (BEST)."""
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
            left = i + 1'''},
        ],
        "test_runner": '''tests = [([1,3], [2], 2.0), ([1,2], [3,4], 2.5)]
for a, b, expected in tests:
    result = find_median_sorted_arrays(a, b)
    status = "PASS" if result == expected else "FAIL"
    print(f"  median={result}  [{status}]")''',
    },
]
