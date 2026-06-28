PROBLEMS = [
    {
        "category": "sliding-window",
        "category_label": "Sliding Window",
        "slug": "best-time-to-buy-and-sell-stock-problem",
        "number": 121,
        "title": "Best Time to Buy and Sell Stock",
        "difficulty": "Easy",
        "url_slug": "best-time-to-buy-and-sell-stock",
        "question": """Find max profit from one buy and one sell. You must buy before you sell.""",
        "best": "max_profit_sliding_min",
        "alias": "max_profit",
        "solutions": [
            {"code": '''def max_profit_brute(prices: list[int]) -> int:
    """Solution 1: Try every buy/sell pair — O(n²)."""
    best = 0
    for i in range(len(prices)):
        for j in range(i + 1, len(prices)):
            best = max(best, prices[j] - prices[i])
    return best'''},
            {"code": '''def max_profit_sliding_min(prices: list[int]) -> int:
    """Solution 2: Track min price so far (BEST — O(n))."""
    min_price = float("inf")  # Cheapest buy seen
    best = 0  # Max profit
    for price in prices:  # Each day
        min_price = min(min_price, price)  # Update cheapest buy
        best = max(best, price - min_price)  # Sell today profit
    return best'''},
        ],
        "test_runner": '''tests = [([7,1,5,3,6,4], 5), ([7,6,4,3,1], 0)]
for prices, expected in tests:
    result = max_profit(prices)
    status = "PASS" if result == expected else "FAIL"
    print(f"  prices={prices} -> {result}  [{status}]")''',
    },
    {
        "category": "sliding-window",
        "category_label": "Sliding Window",
        "slug": "longest-substring-without-repeating-characters-problem",
        "number": 3,
        "title": "Longest Substring Without Repeating Characters",
        "difficulty": "Medium",
        "url_slug": "longest-substring-without-repeating-characters",
        "question": """Find the length of the longest substring without repeating characters.""",
        "best": "length_of_longest_substring_sliding",
        "alias": "length_of_longest_substring",
        "solutions": [
            {"code": '''def length_of_longest_substring_set(s: str) -> int:
    """Solution 1: Expand window with set — O(n)."""
    seen = set()  # Chars in current window
    left = best = 0  # Window start and best length
    for right, c in enumerate(s):  # Expand right
        while c in seen:  # Shrink until valid
            seen.remove(s[left])
            left += 1
        seen.add(c)  # Include new char
        best = max(best, right - left + 1)  # Update best
    return best'''},
            {"code": '''def length_of_longest_substring_sliding(s: str) -> int:
    """Solution 2: Hash map jump left (BEST — O(n))."""
    last = {}  # char -> last index seen
    left = best = 0  # Window start and best
    for right, c in enumerate(s):  # Expand window
        if c in last and last[c] >= left:  # Repeat inside window
            left = last[c] + 1  # Jump past duplicate
        last[c] = right  # Update last position
        best = max(best, right - left + 1)  # Track max length
    return best'''},
        ],
        "test_runner": '''tests = [("abcabcbb", 3), ("bbbbb", 1), ("pwwkew", 3)]
for s, expected in tests:
    result = length_of_longest_substring(s)
    status = "PASS" if result == expected else "FAIL"
    print(f"  s={s!r} -> {result}  [{status}]")''',
    },
    {
        "category": "sliding-window",
        "category_label": "Sliding Window",
        "slug": "longest-repeating-character-replacement-problem",
        "number": 424,
        "title": "Longest Repeating Character Replacement",
        "difficulty": "Medium",
        "url_slug": "longest-repeating-character-replacement",
        "question": """Return length of longest substring containing same letter after at most k replacements.""",
        "best": "character_replacement_sliding",
        "alias": "character_replacement",
        "solutions": [
            {"code": '''def character_replacement_sliding(s: str, k: int) -> int:
    """Solution 1: Sliding window + max freq (BEST — O(n))."""
    count = {}  # char -> frequency in window
    left = max_freq = best = 0  # Window and stats
    for right, c in enumerate(s):  # Expand right
        count[c] = count.get(c, 0) + 1  # Add char
        max_freq = max(max_freq, count[c])  # Dominant char count
        while (right - left + 1) - max_freq > k:  # Too many replacements needed
            count[s[left]] -= 1  # Shrink from left
            left += 1
        best = max(best, right - left + 1)  # Valid window length
    return best'''},
        ],
        "test_runner": '''tests = [("ABAB", 2, 4), ("AABABBA", 1, 4)]
for s, k, expected in tests:
    result = character_replacement(s, k)
    status = "PASS" if result == expected else "FAIL"
    print(f"  s={s!r}, k={k} -> {result}  [{status}]")''',
    },
    {
        "category": "sliding-window",
        "category_label": "Sliding Window",
        "slug": "permutation-in-string-problem",
        "number": 567,
        "title": "Permutation in String",
        "difficulty": "Medium",
        "url_slug": "permutation-in-string",
        "question": """Return true if s2 contains a permutation of s1.""",
        "best": "check_inclusion_sliding",
        "alias": "check_inclusion",
        "solutions": [
            {"code": '''def check_inclusion_sliding(s1: str, s2: str) -> bool:
    """Solution 1: Fixed-size sliding window with counts (BEST)."""
    if len(s1) > len(s2):  # s1 cannot fit
        return False
    need = [0] * 26  # Frequency needed from s1
    window = [0] * 26  # Current window counts
    for c in s1:  # Build need map
        need[ord(c) - ord("a")] += 1
    required = len(s1)  # Chars still needed to match frequencies
    left = 0  # Window start
    for right, c in enumerate(s2):  # Expand window
        idx = ord(c) - ord("a")
        window[idx] += 1  # Add char to window
        if window[idx] <= need[idx]:  # Still need this char type
            required -= 1
        if right - left + 1 > len(s1):  # Window too large — shrink
            left_c = s2[left]
            li = ord(left_c) - ord("a")
            if window[li] <= need[li]:  # Removing hurts match progress
                required += 1
            window[li] -= 1  # Remove left char
            left += 1
        if required == 0:  # Window matches permutation of s1
            return True
    return False'''},
        ],
        "test_runner": '''tests = [("ab", "eidbaooo", True), ("ab", "eidboaoo", False)]
for s1, s2, expected in tests:
    result = check_inclusion(s1, s2)
    status = "PASS" if result == expected else "FAIL"
    print(f"  s1={s1!r}, s2={s2!r} -> {result}  [{status}]")''',
    },
    {
        "category": "sliding-window",
        "category_label": "Sliding Window",
        "slug": "minimum-window-substring-problem",
        "number": 76,
        "title": "Minimum Window Substring",
        "difficulty": "Hard",
        "url_slug": "minimum-window-substring",
        "question": """Return the minimum window in s that contains all characters of t.""",
        "best": "min_window_sliding",
        "alias": "min_window",
        "solutions": [
            {"code": '''def min_window_sliding(s: str, t: str) -> str:
    """Solution 1: Expand/shrink sliding window (BEST — O(n))."""
    if not t or not s:
        return ""
    need = {}  # Required char counts from t
    for c in t:
        need[c] = need.get(c, 0) + 1
    missing = len(t)  # Chars still needed in window
    left = start = best_len = 0  # Window and best answer
    for right, c in enumerate(s):  # Expand right
        if c in need:  # Relevant char
            if need[c] > 0:  # Still needed
                missing -= 1
            need[c] -= 1  # Use one from need
        while missing == 0:  # Valid window — try shrink
            if best_len == 0 or right - left + 1 < best_len:  # Smaller found
                best_len = right - left + 1
                start = left
            left_c = s[left]
            if left_c in need:  # Removing may break validity
                need[left_c] += 1
                if need[left_c] > 0:
                    missing += 1
            left += 1
    return s[start : start + best_len] if best_len else ""'''},
        ],
        "test_runner": '''tests = [("ADOBECODEBANC", "ABC", "BANC"), ("a", "a", "a"), ("a", "aa", "")]
for s, t, expected in tests:
    result = min_window(s, t)
    status = "PASS" if result == expected else "FAIL"
    print(f"  s={s!r}, t={t!r} -> {result!r}  [{status}]")''',
    },
    {
        "category": "sliding-window",
        "category_label": "Sliding Window",
        "slug": "sliding-window-maximum-problem",
        "number": 239,
        "title": "Sliding Window Maximum",
        "difficulty": "Hard",
        "url_slug": "sliding-window-maximum",
        "question": """Return max value in each sliding window of size k.""",
        "best": "max_sliding_window_deque",
        "alias": "max_sliding_window",
        "solutions": [
            {"code": '''def max_sliding_window_heap(nums: list[int], k: int) -> list[int]:
    """Solution 1: Max heap with stale indices — O(n log n)."""
    import heapq
    heap = []  # (-value, index)
    result = []
    for i, num in enumerate(nums):
        heapq.heappush(heap, (-num, i))  # Push candidate
        if i >= k - 1:  # Window complete
            while heap[0][1] <= i - k:  # Remove out-of-window
                heapq.heappop(heap)
            result.append(-heap[0][0])  # Current max
    return result'''},
            {"code": '''def max_sliding_window_deque(nums: list[int], k: int) -> list[int]:
    """Solution 2: Monotonic deque (BEST — O(n))."""
    from collections import deque
    dq = deque()  # Indices of decreasing values
    result = []  # Max per window
    for i, num in enumerate(nums):  # Process each element
        while dq and dq[0] <= i - k:  # Remove expired index
            dq.popleft()
        while dq and nums[dq[-1]] <= num:  # Maintain decreasing deque
            dq.pop()
        dq.append(i)  # Add current index
        if i >= k - 1:  # Window ready
            result.append(nums[dq[0]])  # Front is max
    return result'''},
        ],
        "test_runner": '''tests = [([1,3,-1,-3,5,3,6,7], 3, [3,3,5,5,6,7]), ([1], 1, [1])]
for nums, k, expected in tests:
    result = max_sliding_window(nums, k)
    status = "PASS" if result == expected else "FAIL"
    print(f"  nums={nums}, k={k} -> {result}  [{status}]")''',
    },
    {
        "category": "sliding-window",
        "category_label": "Sliding Window",
        "slug": "max-consecutive-ones-iii-problem",
        "number": 1004,
        "title": "Max Consecutive Ones III",
        "difficulty": "Medium",
        "url_slug": "max-consecutive-ones-iii",
        "question": """Return max consecutive 1s if you can flip at most k 0s.""",
        "best": "longest_ones_sliding",
        "alias": "longest_ones",
        "solutions": [
            {"code": '''def longest_ones_sliding(nums: list[int], k: int) -> int:
    """Solution 1: Sliding window counting zeros (BEST)."""
    left = zeros = best = 0  # Window state
    for right, val in enumerate(nums):  # Expand
        if val == 0:  # Zero in window
            zeros += 1
        while zeros > k:  # Too many flips needed
            if nums[left] == 0:
                zeros -= 1
            left += 1
        best = max(best, right - left + 1)  # Valid window size
    return best'''},
        ],
        "test_runner": '''tests = [([1,1,1,0,0,0,1,1,1,1,0], 2, 6), ([0,0,1,1,0,0,1,1,1,0,1,1,0,0,0,1,1,1,1], 3, 10)]
for nums, k, expected in tests:
    result = longest_ones(nums, k)
    status = "PASS" if result == expected else "FAIL"
    print(f"  nums={nums}, k={k} -> {result}  [{status}]")''',
    },
]
