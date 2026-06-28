PROBLEMS = [
    {
        "category": "two-pointers",
        "category_label": "Two Pointers",
        "slug": "valid-palindrome-problem",
        "number": 125,
        "title": "Valid Palindrome",
        "difficulty": "Easy",
        "url_slug": "valid-palindrome",
        "question": """Given a string s, return true if it is a palindrome after converting to lowercase and removing non-alphanumeric.""",
        "best": "is_palindrome_two_pointers",
        "alias": "is_palindrome",
        "solutions": [
            {"code": '''def is_palindrome_reverse(s: str) -> bool:
    """Solution 1: Filter + reverse compare."""
    cleaned = "".join(c.lower() for c in s if c.isalnum())  # Keep alnum only
    return cleaned == cleaned[::-1]  # Compare with reverse'''},
            {"code": '''def is_palindrome_two_pointers(s: str) -> bool:
    """Solution 2: Two pointers (BEST — O(n), O(1) extra)."""
    left, right = 0, len(s) - 1  # Start at both ends
    while left < right:  # Move inward
        while left < right and not s[left].isalnum():  # Skip left non-alnum
            left += 1
        while left < right and not s[right].isalnum():  # Skip right non-alnum
            right -= 1
        if s[left].lower() != s[right].lower():  # Mismatch
            return False
        left += 1  # Shrink window
        right -= 1
    return True'''},
        ],
        "test_runner": '''tests = [("A man, a plan, a canal: Panama", True), ("race a car", False), (" ", True)]
for s, expected in tests:
    result = is_palindrome(s)
    status = "PASS" if result == expected else "FAIL"
    print(f"  s={s!r} -> {result}  [{status}]")''',
    },
    {
        "category": "two-pointers",
        "category_label": "Two Pointers",
        "slug": "two-sum-ii-problem",
        "number": 167,
        "title": "Two Sum II - Input Array Is Sorted",
        "difficulty": "Medium",
        "url_slug": "two-sum-ii-input-array-is-sorted",
        "question": """Find two numbers in sorted array that add up to target. Return 1-indexed positions.""",
        "best": "two_sum_ii_two_pointers",
        "alias": "two_sum_ii",
        "solutions": [
            {"code": '''def two_sum_ii_hash_map(numbers: list[int], target: int) -> list[int]:
    """Solution 1: Hash map — O(n) space."""
    seen = {}  # value -> 1-based index
    for i, num in enumerate(numbers, start=1):
        comp = target - num
        if comp in seen:
            return [seen[comp], i]
        seen[num] = i
    return []'''},
            {"code": '''def two_sum_ii_two_pointers(numbers: list[int], target: int) -> list[int]:
    """Solution 2: Two pointers (BEST — O(1) space)."""
    left, right = 0, len(numbers) - 1  # Smallest and largest
    while left < right:  # Converge
        total = numbers[left] + numbers[right]  # Current sum
        if total == target:  # Found pair
            return [left + 1, right + 1]  # 1-indexed
        if total < target:  # Need larger sum
            left += 1
        else:  # Need smaller sum
            right -= 1
    return []'''},
        ],
        "test_runner": '''tests = [([2,7,11,15], 9, [1,2]), ([2,3,4], 6, [1,3])]
for nums, target, expected in tests:
    result = two_sum_ii(nums, target)
    status = "PASS" if result == expected else "FAIL"
    print(f"  nums={nums}, target={target} -> {result}  [{status}]")''',
    },
    {
        "category": "two-pointers",
        "category_label": "Two Pointers",
        "slug": "3sum-problem",
        "number": 15,
        "title": "3Sum",
        "difficulty": "Medium",
        "url_slug": "3sum",
        "question": """Return all unique triplets in nums that sum to zero.""",
        "best": "three_sum_sorted",
        "alias": "three_sum",
        "solutions": [
            {"code": '''def three_sum_sorted(nums: list[int]) -> list[list[int]]:
    """Solution 1: Sort + fix one + two pointers (BEST — O(n²))."""
    nums.sort()  # Enable two-pointer search
    result = []  # Unique triplets
    n = len(nums)
    for i in range(n - 2):  # Fix first element
        if i > 0 and nums[i] == nums[i - 1]:  # Skip duplicates
            continue
        left, right = i + 1, n - 1  # Pair search window
        while left < right:
            total = nums[i] + nums[left] + nums[right]  # Triplet sum
            if total == 0:  # Valid triplet
                result.append([nums[i], nums[left], nums[right]])
                left += 1
                right -= 1
                while left < right and nums[left] == nums[left - 1]:  # Dedupe left
                    left += 1
                while left < right and nums[right] == nums[right + 1]:  # Dedupe right
                    right -= 1
            elif total < 0:  # Too small
                left += 1
            else:  # Too large
                right -= 1
    return result'''},
        ],
        "test_runner": '''result = three_sum([-1, 0, 1, 2, -1, -4])
expected = sorted([[-1, -1, 2], [-1, 0, 1]])
print(f"  result={sorted(result)}  [{'PASS' if sorted(result) == expected else 'FAIL'}]")''',
    },
    {
        "category": "two-pointers",
        "category_label": "Two Pointers",
        "slug": "container-with-most-water-problem",
        "number": 11,
        "title": "Container With Most Water",
        "difficulty": "Medium",
        "url_slug": "container-with-most-water",
        "question": """Find two lines that together with the x-axis form a container holding the most water.""",
        "best": "max_area_two_pointers",
        "alias": "max_area",
        "solutions": [
            {"code": '''def max_area_brute(height: list[int]) -> int:
    """Solution 1: Check all pairs — O(n²)."""
    best = 0
    for i in range(len(height)):
        for j in range(i + 1, len(height)):
            best = max(best, min(height[i], height[j]) * (j - i))
    return best'''},
            {"code": '''def max_area_two_pointers(height: list[int]) -> int:
    """Solution 2: Two pointers (BEST — O(n))."""
    left, right = 0, len(height) - 1  # Widest container
    best = 0  # Max water
    while left < right:  # Shrink window
        best = max(best, min(height[left], height[right]) * (right - left))  # Area
        if height[left] < height[right]:  # Move shorter line
            left += 1
        else:
            right -= 1
    return best'''},
        ],
        "test_runner": '''tests = [([1,8,6,2,5,4,8,3,7], 49), ([1,1], 1)]
for h, expected in tests:
    result = max_area(h)
    status = "PASS" if result == expected else "FAIL"
    print(f"  height={h} -> {result}  [{status}]")''',
    },
    {
        "category": "two-pointers",
        "category_label": "Two Pointers",
        "slug": "trapping-rain-water-problem",
        "number": 42,
        "title": "Trapping Rain Water",
        "difficulty": "Hard",
        "url_slug": "trapping-rain-water",
        "question": """Compute how much water can be trapped after raining on elevation map.""",
        "best": "trap_two_pointers",
        "alias": "trap",
        "solutions": [
            {"code": '''def trap_prefix_suffix(height: list[int]) -> int:
    """Solution 1: Precompute max left/right — O(n) space."""
    n = len(height)
    if n == 0:
        return 0
    left_max = [0] * n  # Max height to the left
    right_max = [0] * n  # Max height to the right
    left_max[0] = height[0]
    for i in range(1, n):
        left_max[i] = max(left_max[i - 1], height[i])
    right_max[-1] = height[-1]
    for i in range(n - 2, -1, -1):
        right_max[i] = max(right_max[i + 1], height[i])
    water = 0
    for i in range(n):
        water += min(left_max[i], right_max[i]) - height[i]  # Trapped at i
    return water'''},
            {"code": '''def trap_two_pointers(height: list[int]) -> int:
    """Solution 2: Two pointers (BEST — O(1) space)."""
    left, right = 0, len(height) - 1  # Window edges
    left_max = right_max = 0  # Max seen from each side
    water = 0  # Total trapped
    while left < right:  # Process shorter side
        if height[left] < height[right]:  # Left is bottleneck
            left_max = max(left_max, height[left])  # Update left max
            water += left_max - height[left]  # Water at left
            left += 1
        else:  # Right is bottleneck
            right_max = max(right_max, height[right])
            water += right_max - height[right]
            right -= 1
    return water'''},
        ],
        "test_runner": '''tests = [([0,1,0,2,1,0,1,3,2,1,2,1], 6), ([4,2,0,3,2,5], 9)]
for h, expected in tests:
    result = trap(h)
    status = "PASS" if result == expected else "FAIL"
    print(f"  height={h} -> {result}  [{status}]")''',
    },
]
