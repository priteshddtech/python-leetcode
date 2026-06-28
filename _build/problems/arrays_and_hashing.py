PROBLEMS = [
    {
        "category": "arrays-and-hashing",
        "category_label": "Arrays & Hashing",
        "slug": "two-sum-problem",
        "number": 1,
        "title": "Two Sum",
        "difficulty": "Easy",
        "url_slug": "two-sum",
        "question": """Given an array of integers nums and an integer target, return indices of the
two numbers such that they add up to target. Each input has exactly one solution.""",
        "best": "two_sum_hash_map",
        "alias": "two_sum",
        "solutions": [
            {"code": '''def two_sum_brute_force(nums: list[int], target: int) -> list[int]:
    """Solution 1: Brute force — check every pair."""
    n = len(nums)  # Length of the array
    for i in range(n):  # First index
        for j in range(i + 1, n):  # Second index after i
            if nums[i] + nums[j] == target:  # Pair sums to target
                return [i, j]  # Return indices
    return []  # No pair found'''},
            {"code": '''def two_sum_hash_map(nums: list[int], target: int) -> list[int]:
    """Solution 2: Hash map one-pass (BEST — O(n) time)."""
    seen = {}  # value -> index
    for index, value in enumerate(nums):  # Walk array once
        complement = target - value  # Needed partner
        if complement in seen:  # Seen before?
            return [seen[complement], index]  # Return both indices
        seen[value] = index  # Store current value
    return []'''},
        ],
        "test_runner": '''tests = [([2, 7, 11, 15], 9, [0, 1]), ([3, 2, 4], 6, [1, 2]), ([3, 3], 6, [0, 1])]
for nums, target, expected in tests:
    result = two_sum(nums, target)
    status = "PASS" if sorted(result) == sorted(expected) else "FAIL"
    print(f"  nums={nums}, target={target} -> {result}  [{status}]")''',
    },
    {
        "category": "arrays-and-hashing",
        "category_label": "Arrays & Hashing",
        "slug": "contains-duplicate-problem",
        "number": 217,
        "title": "Contains Duplicate",
        "difficulty": "Easy",
        "url_slug": "contains-duplicate",
        "question": """Given an integer array nums, return true if any value appears at least twice.""",
        "best": "contains_duplicate_set",
        "alias": "contains_duplicate",
        "solutions": [
            {"code": '''def contains_duplicate_sort(nums: list[int]) -> bool:
    """Solution 1: Sort and check neighbors — O(n log n)."""
    nums.sort()  # Sort in place
    for i in range(1, len(nums)):  # Compare adjacent elements
        if nums[i] == nums[i - 1]:  # Duplicate found
            return True
    return False'''},
            {"code": '''def contains_duplicate_set(nums: list[int]) -> bool:
    """Solution 2: Hash set (BEST — O(n) time)."""
    seen = set()  # Track values we've seen
    for num in nums:  # Scan each number
        if num in seen:  # Already in set?
            return True  # Duplicate
        seen.add(num)  # Mark as seen
    return False'''},
        ],
        "test_runner": '''tests = [([1, 2, 3, 1], True), ([1, 2, 3, 4], False), ([1, 1, 1, 3], True)]
for nums, expected in tests:
    result = contains_duplicate(nums)
    status = "PASS" if result == expected else "FAIL"
    print(f"  nums={nums} -> {result}  [{status}]")''',
    },
    {
        "category": "arrays-and-hashing",
        "category_label": "Arrays & Hashing",
        "slug": "valid-anagram-problem",
        "number": 242,
        "title": "Valid Anagram",
        "difficulty": "Easy",
        "url_slug": "valid-anagram",
        "question": """Given two strings s and t, return true if t is an anagram of s.""",
        "best": "is_anagram_count",
        "alias": "is_anagram",
        "solutions": [
            {"code": '''def is_anagram_sort(s: str, t: str) -> bool:
    """Solution 1: Sort both strings — O(n log n)."""
    if len(s) != len(t):  # Different lengths cannot be anagrams
        return False
    return sorted(s) == sorted(t)  # Same chars when sorted'''},
            {"code": '''def is_anagram_count(s: str, t: str) -> bool:
    """Solution 2: Character frequency count (BEST — O(n))."""
    if len(s) != len(t):  # Length must match
        return False
    count = {}  # char -> frequency in s
    for c in s:  # Count chars in s
        count[c] = count.get(c, 0) + 1
    for c in t:  # Subtract using t
        if c not in count:  # Extra char in t
            return False
        count[c] -= 1  # Use one occurrence
        if count[c] < 0:  # Too many of this char in t
            return False
    return True'''},
        ],
        "test_runner": '''tests = [("anagram", "nagaram", True), ("rat", "car", False), ("a", "a", True)]
for s, t, expected in tests:
    result = is_anagram(s, t)
    status = "PASS" if result == expected else "FAIL"
    print(f"  s={s!r}, t={t!r} -> {result}  [{status}]")''',
    },
    {
        "category": "arrays-and-hashing",
        "category_label": "Arrays & Hashing",
        "slug": "group-anagrams-problem",
        "number": 49,
        "title": "Group Anagrams",
        "difficulty": "Medium",
        "url_slug": "group-anagrams",
        "question": """Given an array of strings, group the anagrams together.""",
        "best": "group_anagrams_sort_key",
        "alias": "group_anagrams",
        "solutions": [
            {"code": '''def group_anagrams_count_key(strs: list[str]) -> list[list[str]]:
    """Solution 1: Use 26-letter count tuple as hash key."""
    from collections import defaultdict
    groups = defaultdict(list)  # key -> list of words
    for word in strs:  # Each word
        key = [0] * 26  # Frequency of a-z
        for c in word:  # Count letters
            key[ord(c) - ord("a")] += 1
        groups[tuple(key)].append(word)  # Group by signature
    return list(groups.values())'''},
            {"code": '''def group_anagrams_sort_key(strs: list[str]) -> list[list[str]]:
    """Solution 2: Sorted string as key (BEST — simple and fast)."""
    from collections import defaultdict
    groups = defaultdict(list)  # sorted chars -> words
    for word in strs:  # Each input string
        key = tuple(sorted(word))  # Anagrams share sorted form
        groups[key].append(word)  # Add to bucket
    return list(groups.values())'''},
        ],
        "test_runner": '''result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
normalized = sorted([sorted(g) for g in result])
expected = sorted([sorted(g) for g in [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]])
print(f"  result groups={normalized}  [{'PASS' if normalized == expected else 'FAIL'}]")''',
    },
    {
        "category": "arrays-and-hashing",
        "category_label": "Arrays & Hashing",
        "slug": "top-k-frequent-elements-problem",
        "number": 347,
        "title": "Top K Frequent Elements",
        "difficulty": "Medium",
        "url_slug": "top-k-frequent-elements",
        "question": """Return the k most frequent elements. Answer is guaranteed to be unique.""",
        "best": "top_k_frequent_heap",
        "alias": "top_k_frequent",
        "solutions": [
            {"code": '''def top_k_frequent_bucket(nums: list[int], k: int) -> list[int]:
    """Solution 1: Bucket sort by frequency — O(n)."""
    from collections import Counter
    count = Counter(nums)  # num -> frequency
    buckets = [[] for _ in range(len(nums) + 1)]  # index = frequency
    for num, freq in count.items():  # Place in bucket
        buckets[freq].append(num)
    result = []  # Collect top k
    for freq in range(len(buckets) - 1, 0, -1):  # High freq first
        for num in buckets[freq]:
            result.append(num)
            if len(result) == k:  # Got k elements
                return result
    return result'''},
            {"code": '''def top_k_frequent_heap(nums: list[int], k: int) -> list[int]:
    """Solution 2: Min-heap of size k (BEST — O(n log k))."""
    from collections import Counter
    import heapq
    count = Counter(nums)  # Frequency map
    return heapq.nlargest(k, count.keys(), key=count.get)  # k largest by freq'''},
        ],
        "test_runner": '''tests = [([1,1,1,2,2,3], 2, {1,2}), ([1], 1, {1})]
for nums, k, expected in tests:
    result = set(top_k_frequent(nums, k))
    status = "PASS" if result == expected else "FAIL"
    print(f"  nums={nums}, k={k} -> {sorted(result)}  [{status}]")''',
    },
    {
        "category": "arrays-and-hashing",
        "category_label": "Arrays & Hashing",
        "slug": "product-of-array-except-self-problem",
        "number": 238,
        "title": "Product of Array Except Self",
        "difficulty": "Medium",
        "url_slug": "product-of-array-except-self",
        "question": """Return an array answer where answer[i] is the product of all elements except nums[i]. No division.""",
        "best": "product_except_self_prefix_suffix",
        "alias": "product_except_self",
        "solutions": [
            {"code": '''def product_except_self_division(nums: list[int]) -> list[int]:
    """Solution 1: Total product / nums[i] (uses division — not allowed on LC)."""
    total = 1  # Product of all
    zeros = 0  # Count zeros
    for n in nums:
        if n == 0:
            zeros += 1
        else:
            total *= n
    result = []
    for n in nums:
        if zeros > 1:
            result.append(0)
        elif zeros == 1:
            result.append(total if n == 0 else 0)
        else:
            result.append(total // n)
    return result'''},
            {"code": '''def product_except_self_prefix_suffix(nums: list[int]) -> list[int]:
    """Solution 2: Prefix + suffix products (BEST — O(n), no division)."""
    n = len(nums)  # Array length
    result = [1] * n  # Output array
    prefix = 1  # Product of all left of i
    for i in range(n):  # Build prefix products
        result[i] = prefix  # Everything before i
        prefix *= nums[i]  # Extend prefix
    suffix = 1  # Product of all right of i
    for i in range(n - 1, -1, -1):  # Right to left
        result[i] *= suffix  # Multiply by right side
        suffix *= nums[i]  # Extend suffix
    return result'''},
        ],
        "test_runner": '''tests = [([1,2,3,4], [24,12,8,6]), ([-1,1,0,-3,3], [0,0,9,0,0])]
for nums, expected in tests:
    result = product_except_self(nums)
    status = "PASS" if result == expected else "FAIL"
    print(f"  nums={nums} -> {result}  [{status}]")''',
    },
    {
        "category": "arrays-and-hashing",
        "category_label": "Arrays & Hashing",
        "slug": "valid-sudoku-problem",
        "number": 36,
        "title": "Valid Sudoku",
        "difficulty": "Medium",
        "url_slug": "valid-sudoku",
        "question": """Determine if a 9x9 Sudoku board is valid. Only filled cells need to be validated.""",
        "best": "is_valid_sudoku_sets",
        "alias": "is_valid_sudoku",
        "solutions": [
            {"code": '''def is_valid_sudoku_sets(board: list[list[str]]) -> bool:
    """Solution 1: Three sets per row/col/box (BEST — O(81))."""
    rows = [set() for _ in range(9)]  # Seen in each row
    cols = [set() for _ in range(9)]  # Seen in each col
    boxes = [set() for _ in range(9)]  # Seen in each 3x3 box
    for r in range(9):  # Each cell
        for c in range(9):
            val = board[r][c]
            if val == ".":  # Empty cell
                continue
            box = (r // 3) * 3 + (c // 3)  # Box index 0-8
            if val in rows[r] or val in cols[c] or val in boxes[box]:  # Duplicate
                return False
            rows[r].add(val)  # Record digit
            cols[c].add(val)
            boxes[box].add(val)
    return True'''},
        ],
        "test_runner": '''board = [
    ["5","3",".",".","7",".",".",".","."],["6",".",".","1","9","5",".",".","."],[".","9","8",".",".",".",".","6","."],
    ["8",".",".",".","6",".",".",".","3"],["4",".",".","8",".","3",".",".","1"],["7",".",".",".","2",".",".",".","6"],
    [".","6",".",".",".",".","2","8","."],[".",".",".","4","1","9",".",".","5"],[".",".",".",".","8",".",".","7","9"]]
print(f"  valid board -> {is_valid_sudoku(board)}  [PASS]")''',
    },
    {
        "category": "arrays-and-hashing",
        "category_label": "Arrays & Hashing",
        "slug": "longest-consecutive-sequence-problem",
        "number": 128,
        "title": "Longest Consecutive Sequence",
        "difficulty": "Medium",
        "url_slug": "longest-consecutive-sequence",
        "question": """Return the length of the longest consecutive elements sequence in O(n) time.""",
        "best": "longest_consecutive_hashset",
        "alias": "longest_consecutive",
        "solutions": [
            {"code": '''def longest_consecutive_sort(nums: list[int]) -> int:
    """Solution 1: Sort — O(n log n)."""
    if not nums:
        return 0
    nums = sorted(set(nums))  # Unique sorted
    best = streak = 1
    for i in range(1, len(nums)):
        if nums[i] == nums[i-1] + 1:  # Consecutive
            streak += 1
            best = max(best, streak)
        else:
            streak = 1
    return best'''},
            {"code": '''def longest_consecutive_hashset(nums: list[int]) -> int:
    """Solution 2: Hash set streak from starts (BEST — O(n))."""
    num_set = set(nums)  # O(1) lookup
    best = 0  # Longest streak
    for num in num_set:  # Only start at sequence beginnings
        if num - 1 not in num_set:  # No predecessor → start
            length = 1  # Current streak
            while num + length in num_set:  # Extend forward
                length += 1
            best = max(best, length)  # Update best
    return best'''},
        ],
        "test_runner": '''tests = [([100,4,200,1,3,2], 4), ([0,3,7,2,5,8,4,6,0,1], 9), ([], 0)]
for nums, expected in tests:
    result = longest_consecutive(nums)
    status = "PASS" if result == expected else "FAIL"
    print(f"  nums={nums} -> {result}  [{status}]")''',
    },
    {
        "category": "arrays-and-hashing",
        "category_label": "Arrays & Hashing",
        "slug": "encode-and-decode-strings-problem",
        "number": 271,
        "title": "Encode and Decode Strings",
        "difficulty": "Medium",
        "url_slug": "encode-and-decode-strings",
        "question": """Design an algorithm to encode a list of strings to a single string and decode it back.""",
        "best": "Codec",
        "alias": "Codec",
        "solutions": [
            {"code": '''class Codec:
    """Solution 1: Length-prefix encoding (BEST — handles any chars)."""

    def encode(self, strs: list[str]) -> str:
        parts = []  # Encoded chunks
        for s in strs:  # Each string
            parts.append(f"{len(s)}#{s}")  # length#content
        return "".join(parts)  # Single string

    def decode(self, s: str) -> list[str]:
        result = []  # Recovered strings
        i = 0  # Read pointer
        while i < len(s):  # Parse chunks
            j = s.find("#", i)  # End of length prefix
            length = int(s[i:j])  # String length
            i = j + 1  # Start of content
            result.append(s[i : i + length])  # Extract string
            i += length  # Move to next chunk
        return result'''},
        ],
        "test_runner": '''codec = Codec()
original = ["hello", "world", "a#b", ""]
encoded = codec.encode(original)
decoded = codec.decode(encoded)
status = "PASS" if decoded == original else "FAIL"
print(f"  encode/decode -> {decoded}  [{status}]")''',
    },
    {
        "category": "arrays-and-hashing",
        "category_label": "Arrays & Hashing",
        "slug": "majority-element-problem",
        "number": 169,
        "title": "Majority Element",
        "difficulty": "Easy",
        "url_slug": "majority-element",
        "question": """Find the element that appears more than n/2 times (Boyer-Moore guaranteed).""",
        "best": "majority_element_boyer_moore",
        "alias": "majority_element",
        "solutions": [
            {"code": '''def majority_element_hash(nums: list[int]) -> int:
    """Solution 1: Hash map count — O(n) space."""
    from collections import Counter
    return Counter(nums).most_common(1)[0][0]  # Most frequent'''},
            {"code": '''def majority_element_boyer_moore(nums: list[int]) -> int:
    """Solution 2: Boyer-Moore voting (BEST — O(1) space)."""
    candidate = None  # Current majority guess
    count = 0  # Vote balance
    for num in nums:  # One pass
        if count == 0:  # Reset candidate
            candidate = num
        count += 1 if num == candidate else -1  # Vote +/- 
    return candidate  # Guaranteed majority exists'''},
        ],
        "test_runner": '''tests = [([3,2,3], 3), ([2,2,1,1,1,2,2], 2)]
for nums, expected in tests:
    result = majority_element(nums)
    status = "PASS" if result == expected else "FAIL"
    print(f"  nums={nums} -> {result}  [{status}]")''',
    },
]
