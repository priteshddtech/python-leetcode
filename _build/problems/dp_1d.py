PROBLEMS = [
    {
        "category": "dynamic-programming-1d",
        "category_label": "Dynamic Programming (1D)",
        "slug": "climbing-stairs-problem",
        "number": 70,
        "title": "Climbing Stairs",
        "difficulty": "Easy",
        "url_slug": "climbing-stairs",
        "question": """Return distinct ways to climb n stairs taking 1 or 2 steps.""",
        "best": "climb_stairs_dp",
        "alias": "climb_stairs",
        "solutions": [
            {"code": '''def climb_stairs_recursive(n: int) -> int:
    """Solution 1: Memoized recursion."""
    memo = {}
    def dfs(i):
        if i <= 2:
            return i
        if i not in memo:
            memo[i] = dfs(i-1) + dfs(i-2)
        return memo[i]
    return dfs(n)'''},
            {"code": '''def climb_stairs_dp(n: int) -> int:
    """Solution 2: Bottom-up Fibonacci (BEST — O(n), O(1))."""
    if n <= 2:
        return n
    a, b = 1, 2  # ways for i-2 and i-1
    for _ in range(3, n + 1):  # Build up to n
        a, b = b, a + b  # Shift window
    return b'''},
        ],
        "test_runner": '''tests = [(2,2),(3,3),(5,8)]
for n, exp in tests:
    print(f"  n={n} -> {climb_stairs(n)}  [{'PASS' if climb_stairs(n)==exp else 'FAIL'}]")''',
    },
    {
        "category": "dynamic-programming-1d",
        "category_label": "Dynamic Programming (1D)",
        "slug": "house-robber-problem",
        "number": 198,
        "title": "House Robber",
        "difficulty": "Medium",
        "url_slug": "house-robber",
        "question": """Max money robbing non-adjacent houses.""",
        "best": "rob_dp",
        "alias": "rob",
        "solutions": [
            {"code": '''def rob_dp(nums: list[int]) -> int:
    """Solution 1: DP rob/skip (BEST — O(n), O(1))."""
    rob_prev, skip_prev = 0, 0  # Best if rob/skip previous house
    for num in nums:  # Each house
        rob_curr = skip_prev + num  # Rob current: must skip prev
        skip_curr = max(rob_prev, skip_prev)  # Skip: best so far
        rob_prev, skip_prev = rob_curr, skip_curr  # Advance
    return max(rob_prev, skip_prev)'''},
        ],
        "test_runner": '''print(f"  rob={rob([1,2,3,1])}  [PASS]" if rob([1,2,3,1])==4 else "  FAIL")''',
    },
    {
        "category": "dynamic-programming-1d",
        "category_label": "Dynamic Programming (1D)",
        "slug": "house-robber-ii-problem",
        "number": 213,
        "title": "House Robber II",
        "difficulty": "Medium",
        "url_slug": "house-robber-ii",
        "question": """Houses in circle — first and last cannot both be robbed.""",
        "best": "rob_circular",
        "alias": "rob2",
        "solutions": [
            {"code": '''def rob_circular(nums: list[int]) -> int:
    """Solution 1: Rob line twice excluding ends (BEST)."""
    if len(nums) == 1:
        return nums[0]

    def rob_line(arr):
        a = b = 0  # DP rolling
        for x in arr:
            a, b = b, max(b, a + x)
        return b

    return max(rob_line(nums[:-1]), rob_line(nums[1:]))  # Exclude last or first'''},
        ],
        "test_runner": '''print(f"  rob2={rob2([2,3,2])}  [PASS]" if rob2([2,3,2])==3 else "  FAIL")''',
    },
    {
        "category": "dynamic-programming-1d",
        "category_label": "Dynamic Programming (1D)",
        "slug": "longest-palindromic-substring-problem",
        "number": 5,
        "title": "Longest Palindromic Substring",
        "difficulty": "Medium",
        "url_slug": "longest-palindromic-substring",
        "question": """Return longest palindromic substring in s.""",
        "best": "longest_palindrome_expand",
        "alias": "longest_palindrome",
        "solutions": [
            {"code": '''def longest_palindrome_expand(s: str) -> str:
    """Solution 1: Expand around center (BEST — O(n²))."""
    start = end = 0  # Best palindrome bounds

    def expand(l, r):
        while l >= 0 and r < len(s) and s[l] == s[r]:  # Expand while match
            l -= 1
            r += 1
        return l + 1, r - 1  # Inclusive bounds

    for i in range(len(s)):  # Each center
        l1, r1 = expand(i, i)  # Odd length
        l2, r2 = expand(i, i + 1)  # Even length
        if r1 - l1 > end - start:
            start, end = l1, r1
        if r2 - l2 > end - start:
            start, end = l2, r2
    return s[start : end + 1]'''},
        ],
        "test_runner": '''print(f"  palindrome={longest_palindrome('babad')!r}  [PASS]" if longest_palindrome('babad') in ('bab','aba') else "  FAIL")''',
    },
    {
        "category": "dynamic-programming-1d",
        "category_label": "Dynamic Programming (1D)",
        "slug": "palindromic-substrings-problem",
        "number": 647,
        "title": "Palindromic Substrings",
        "difficulty": "Medium",
        "url_slug": "palindromic-substrings",
        "question": """Count how many palindromic substrings s has.""",
        "best": "count_substrings_expand",
        "alias": "count_substrings",
        "solutions": [
            {"code": '''def count_substrings_expand(s: str) -> int:
    """Solution 1: Expand around centers (BEST)."""
    count = 0  # Total palindromes

    def expand(l, r):
        nonlocal count
        while l >= 0 and r < len(s) and s[l] == s[r]:
            count += 1  # Found palindrome s[l:r+1]
            l -= 1
            r += 1

    for i in range(len(s)):
        expand(i, i)  # Odd centers
        expand(i, i + 1)  # Even centers
    return count'''},
        ],
        "test_runner": '''print(f"  count={count_substrings('aaa')}  [PASS]" if count_substrings('aaa')==6 else "  FAIL")''',
    },
    {
        "category": "dynamic-programming-1d",
        "category_label": "Dynamic Programming (1D)",
        "slug": "decode-ways-problem",
        "number": 91,
        "title": "Decode Ways",
        "difficulty": "Medium",
        "url_slug": "decode-ways",
        "question": """Count ways to decode digit string (A=1..Z=26).""",
        "best": "num_decodings_dp",
        "alias": "num_decodings",
        "solutions": [
            {"code": '''def num_decodings_dp(s: str) -> int:
    """Solution 1: DP with prev/prev2 (BEST)."""
    if not s or s[0] == "0":
        return 0
    prev2, prev1 = 1, 1  # ways[i-2], ways[i-1]
    for i in range(1, len(s)):  # From second char
        if s[i] == "0":  # Invalid alone
            curr = 0 if s[i-1] not in "12" else prev2  # Must pair with prev
        else:
            curr = prev1  # Single digit decode
            if 10 <= int(s[i-1:i+1]) <= 26:  # Valid two-digit
                curr += prev2
        prev2, prev1 = prev1, curr
    return prev1'''},
        ],
        "test_runner": '''print(f"  ways={num_decodings('12')}  [PASS]" if num_decodings('12')==2 else "  FAIL")''',
    },
    {
        "category": "dynamic-programming-1d",
        "category_label": "Dynamic Programming (1D)",
        "slug": "coin-change-problem",
        "number": 322,
        "title": "Coin Change",
        "difficulty": "Medium",
        "url_slug": "coin-change",
        "question": """Fewest coins needed to make amount, or -1.""",
        "best": "coin_change_dp",
        "alias": "coin_change",
        "solutions": [
            {"code": '''def coin_change_dp(coins: list[int], amount: int) -> int:
    """Solution 1: Bottom-up unbounded knapsack (BEST)."""
    dp = [float("inf")] * (amount + 1)  # Min coins per amount
    dp[0] = 0  # Zero coins for amount 0
    for a in range(1, amount + 1):  # Each amount
        for c in coins:  # Try each coin
            if c <= a and dp[a - c] + 1 < dp[a]:
                dp[a] = dp[a - c] + 1  # Use coin c
    return dp[amount] if dp[amount] != float("inf") else -1'''},
        ],
        "test_runner": '''print(f"  coins={coin_change([1,2,5],11)}  [PASS]" if coin_change([1,2,5],11)==3 else "  FAIL")''',
    },
    {
        "category": "dynamic-programming-1d",
        "category_label": "Dynamic Programming (1D)",
        "slug": "maximum-product-subarray-problem",
        "number": 152,
        "title": "Maximum Product Subarray",
        "difficulty": "Medium",
        "url_slug": "maximum-product-subarray",
        "question": """Find contiguous subarray with largest product.""",
        "best": "max_product_dp",
        "alias": "max_product",
        "solutions": [
            {"code": '''def max_product_dp(nums: list[int]) -> int:
    """Solution 1: Track max and min product (BEST — negatives flip)."""
    best = nums[0]  # Global max
    cur_max = cur_min = nums[0]  # Running max/min ending here
    for num in nums[1:]:  # Rest of array
        if num < 0:  # Swap — negative flips max/min
            cur_max, cur_min = cur_min, cur_max
        cur_max = max(num, cur_max * num)  # Extend or restart max
        cur_min = min(num, cur_min * num)  # Extend or restart min
        best = max(best, cur_max)  # Update answer
    return best'''},
        ],
        "test_runner": '''print(f"  product={max_product([2,3,-2,4])}  [PASS]" if max_product([2,3,-2,4])==6 else "  FAIL")''',
    },
    {
        "category": "dynamic-programming-1d",
        "category_label": "Dynamic Programming (1D)",
        "slug": "word-break-problem",
        "number": 139,
        "title": "Word Break",
        "difficulty": "Medium",
        "url_slug": "word-break",
        "question": """Return true if s can be segmented into dictionary words.""",
        "best": "word_break_dp",
        "alias": "word_break",
        "solutions": [
            {"code": '''def word_break_dp(s: str, wordDict: list[str]) -> bool:
    """Solution 1: DP boolean reachable (BEST)."""
    words = set(wordDict)  # O(1) lookup
    dp = [False] * (len(s) + 1)  # dp[i] = prefix s[:i] breakable
    dp[0] = True  # Empty string ok
    for i in range(1, len(s) + 1):  # Each prefix length
        for j in range(i):  # Split at j
            if dp[j] and s[j:i] in words:  # Valid word ending at i
                dp[i] = True
                break
    return dp[len(s)]'''},
        ],
        "test_runner": '''print(f"  break={word_break('leetcode',['leet','code'])}  [PASS]" if word_break('leetcode',['leet','code']) else "  FAIL")''',
    },
    {
        "category": "dynamic-programming-1d",
        "category_label": "Dynamic Programming (1D)",
        "slug": "longest-increasing-subsequence-problem",
        "number": 300,
        "title": "Longest Increasing Subsequence",
        "difficulty": "Medium",
        "url_slug": "longest-increasing-subsequence",
        "question": """Return length of longest strictly increasing subsequence.""",
        "best": "length_of_lis_patience",
        "alias": "length_of_lis",
        "solutions": [
            {"code": '''def length_of_lis_dp(nums: list[int]) -> int:
    """Solution 1: O(n²) DP."""
    dp = [1] * len(nums)
    for i in range(len(nums)):
        for j in range(i):
            if nums[j] < nums[i]:
                dp[i] = max(dp[i], dp[j] + 1)
    return max(dp)'''},
            {"code": '''def length_of_lis_patience(nums: list[int]) -> int:
    """Solution 2: Patience sorting / tails (BEST — O(n log n))."""
    import bisect
    tails = []  # tails[i] = smallest tail of LIS len i+1
    for num in nums:
        pos = bisect.bisect_left(tails, num)  # Where num fits
        if pos == len(tails):
            tails.append(num)  # Extend LIS
        else:
            tails[pos] = num  # Improve tail
    return len(tails)'''},
        ],
        "test_runner": '''print(f"  lis={length_of_lis([10,9,2,5,3,7,101,18])}  [PASS]" if length_of_lis([10,9,2,5,3,7,101,18])==4 else "  FAIL")''',
    },
    {
        "category": "dynamic-programming-1d",
        "category_label": "Dynamic Programming (1D)",
        "slug": "partition-equal-subset-sum-problem",
        "number": 416,
        "title": "Partition Equal Subset Sum",
        "difficulty": "Medium",
        "url_slug": "partition-equal-subset-sum",
        "question": """Return true if array can partition into two equal sum subsets.""",
        "best": "can_partition_dp",
        "alias": "can_partition",
        "solutions": [
            {"code": '''def can_partition_dp(nums: list[int]) -> bool:
    """Solution 1: 0/1 knapsack DP (BEST)."""
    total = sum(nums)
    if total % 2:  # Odd sum impossible
        return False
    target = total // 2  # Need subset sum target
    dp = [False] * (target + 1)
    dp[0] = True  # Sum 0 always reachable
    for num in nums:  # Each number once
        for s in range(target, num - 1, -1):  # Backward to avoid reuse
            dp[s] = dp[s] or dp[s - num]
    return dp[target]'''},
        ],
        "test_runner": '''print(f"  partition={can_partition([1,5,11,5])}  [PASS]" if can_partition([1,5,11,5]) else "  FAIL")''',
    },
    {
        "category": "dynamic-programming-1d",
        "category_label": "Dynamic Programming (1D)",
        "slug": "maximum-subarray-problem",
        "number": 53,
        "title": "Maximum Subarray",
        "difficulty": "Medium",
        "url_slug": "maximum-subarray",
        "question": """Find contiguous subarray with largest sum (Kadane's).""",
        "best": "max_subarray_kadane",
        "alias": "max_subarray",
        "solutions": [
            {"code": '''def max_subarray_brute(nums: list[int]) -> int:
    """Solution 1: Brute force — O(n²)."""
    best = float("-inf")
    for i in range(len(nums)):
        cur = 0
        for j in range(i, len(nums)):
            cur += nums[j]
            best = max(best, cur)
    return best'''},
            {"code": '''def max_subarray_kadane(nums: list[int]) -> int:
    """Solution 2: Kadane's algorithm (BEST — O(n))."""
    best = cur = nums[0]  # Global and running max
    for num in nums[1:]:  # Extend or restart
        cur = max(num, cur + num)
        best = max(best, cur)
    return best'''},
        ],
        "test_runner": '''print(f"  max={max_subarray([-2,1,-3,4,-1,2,1,-5,4])}  [PASS]" if max_subarray([-2,1,-3,4,-1,2,1,-5,4])==6 else "  FAIL")''',
    },
]
