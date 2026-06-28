PROBLEMS = [
    {
        "category": "dynamic-programming-2d",
        "category_label": "Dynamic Programming (2D)",
        "slug": "unique-paths-problem",
        "number": 62,
        "title": "Unique Paths",
        "difficulty": "Medium",
        "url_slug": "unique-paths",
        "question": """Robot from top-left to bottom-right; only right/down moves.""",
        "best": "unique_paths_dp",
        "alias": "unique_paths",
        "solutions": [
            {"code": '''def unique_paths_dp(m: int, n: int) -> int:
    """Solution 1: 1D rolling DP (BEST — O(m*n) time, O(n) space)."""
    row = [1] * n  # Ways to reach each cell in current row
    for _ in range(1, m):  # Each row below first
        for j in range(1, n):  # Can only come from left or above
            row[j] += row[j - 1]  # left + above (row[j] was above)
    return row[-1]'''},
        ],
        "test_runner": '''print(f"  paths={unique_paths(3,7)}  [PASS]" if unique_paths(3,7)==28 else "  FAIL")''',
    },
    {
        "category": "dynamic-programming-2d",
        "category_label": "Dynamic Programming (2D)",
        "slug": "longest-common-subsequence-problem",
        "number": 1143,
        "title": "Longest Common Subsequence",
        "difficulty": "Medium",
        "url_slug": "longest-common-subsequence",
        "question": """Return length of longest common subsequence of two strings.""",
        "best": "longest_common_subsequence_dp",
        "alias": "longest_common_subsequence",
        "solutions": [
            {"code": '''def longest_common_subsequence_dp(text1: str, text2: str) -> int:
    """Solution 1: 2D DP table (BEST)."""
    m, n = len(text1), len(text2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]  # dp[i][j] LCS of prefixes
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if text1[i-1] == text2[j-1]:  # Chars match
                dp[i][j] = dp[i-1][j-1] + 1
            else:  # Skip one char
                dp[i][j] = max(dp[i-1][j], dp[i][j-1])
    return dp[m][n]'''},
        ],
        "test_runner": '''print(f"  lcs={longest_common_subsequence('abcde','ace')}  [PASS]" if longest_common_subsequence('abcde','ace')==3 else "  FAIL")''',
    },
    {
        "category": "dynamic-programming-2d",
        "category_label": "Dynamic Programming (2D)",
        "slug": "coin-change-ii-problem",
        "number": 518,
        "title": "Coin Change II",
        "difficulty": "Medium",
        "url_slug": "coin-change-ii",
        "question": """Count combinations of coins that sum to amount.""",
        "best": "change_combinations_dp",
        "alias": "change",
        "solutions": [
            {"code": '''def change_combinations_dp(amount: int, coins: list[int]) -> int:
    """Solution 1: Unbounded knapsack count (BEST)."""
    dp = [0] * (amount + 1)
    dp[0] = 1  # One way to make 0
    for coin in coins:  # Each coin type
        for a in range(coin, amount + 1):  # Forward — combinations not permutations
            dp[a] += dp[a - coin]
    return dp[amount]'''},
        ],
        "test_runner": '''print(f"  combos={change(5,[1,2,5])}  [PASS]" if change(5,[1,2,5])==4 else "  FAIL")''',
    },
    {
        "category": "dynamic-programming-2d",
        "category_label": "Dynamic Programming (2D)",
        "slug": "target-sum-problem",
        "number": 494,
        "title": "Target Sum",
        "difficulty": "Medium",
        "url_slug": "target-sum",
        "question": """Assign +/- to nums to reach target; count ways.""",
        "best": "find_target_sum_ways_dp",
        "alias": "find_target_sum_ways",
        "solutions": [
            {"code": '''def find_target_sum_ways_dp(nums: list[int], target: int) -> int:
    """Solution 1: Subset sum DP (BEST)."""
    total = sum(nums)
    if (total + target) % 2 or abs(target) > total:
        return 0
    subset = (total + target) // 2  # Need positive subset sum
    dp = [0] * (subset + 1)
    dp[0] = 1
    for num in nums:
        for s in range(subset, num - 1, -1):
            dp[s] += dp[s - num]
    return dp[subset]'''},
        ],
        "test_runner": '''print(f"  ways={find_target_sum_ways([1,1,1,1,1],3)}  [PASS]" if find_target_sum_ways([1,1,1,1,1],3)==5 else "  FAIL")''',
    },
    {
        "category": "dynamic-programming-2d",
        "category_label": "Dynamic Programming (2D)",
        "slug": "interleaving-string-problem",
        "number": 97,
        "title": "Interleaving String",
        "difficulty": "Medium",
        "url_slug": "interleaving-string",
        "question": """Return true if s3 is interleaving of s1 and s2.""",
        "best": "is_interleave_dp",
        "alias": "is_interleave",
        "solutions": [
            {"code": '''def is_interleave_dp(s1: str, s2: str, s3: str) -> bool:
    """Solution 1: 2D DP (BEST)."""
    if len(s1) + len(s2) != len(s3):
        return False
    dp = [[False] * (len(s2) + 1) for _ in range(len(s1) + 1)]
    dp[0][0] = True
    for i in range(len(s1) + 1):
        for j in range(len(s2) + 1):
            if i > 0 and s1[i-1] == s3[i+j-1]:
                dp[i][j] |= dp[i-1][j]
            if j > 0 and s2[j-1] == s3[i+j-1]:
                dp[i][j] |= dp[i][j-1]
    return dp[len(s1)][len(s2)]'''},
        ],
        "test_runner": '''print(f"  interleave={is_interleave('aabcc','dbbca','aadbbcbcac')}  [PASS]" if is_interleave('aabcc','dbbca','aadbbcbcac') else "  FAIL")''',
    },
    {
        "category": "dynamic-programming-2d",
        "category_label": "Dynamic Programming (2D)",
        "slug": "longest-increasing-path-in-matrix-problem",
        "number": 329,
        "title": "Longest Increasing Path in a Matrix",
        "difficulty": "Hard",
        "url_slug": "longest-increasing-path-in-a-matrix",
        "question": """Longest increasing path in matrix (4-directional).""",
        "best": "longest_increasing_path_dfs",
        "alias": "longest_increasing_path",
        "solutions": [
            {"code": '''def longest_increasing_path_dfs(matrix: list[list[int]]) -> int:
    """Solution 1: DFS + memo (BEST)."""
    if not matrix:
        return 0
    rows, cols = len(matrix), len(matrix[0])
    memo = {}  # (r,c) -> best path from cell

    def dfs(r, c):
        if (r, c) in memo:
            return memo[(r, c)]
        best = 1  # At least this cell
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and matrix[nr][nc] > matrix[r][c]:
                best = max(best, 1 + dfs(nr, nc))
        memo[(r, c)] = best
        return best

    return max(dfs(r, c) for r in range(rows) for c in range(cols))'''},
        ],
        "test_runner": '''print(f"  lip={longest_increasing_path([[9,9,4],[6,6,8],[2,1,1]])}  [PASS]" if longest_increasing_path([[9,9,4],[6,6,8],[2,1,1]])==4 else "  FAIL")''',
    },
    {
        "category": "dynamic-programming-2d",
        "category_label": "Dynamic Programming (2D)",
        "slug": "edit-distance-problem",
        "number": 72,
        "title": "Edit Distance",
        "difficulty": "Medium",
        "url_slug": "edit-distance",
        "question": """Minimum operations to convert word1 to word2 (insert/delete/replace).""",
        "best": "min_distance_dp",
        "alias": "min_distance",
        "solutions": [
            {"code": '''def min_distance_dp(word1: str, word2: str) -> int:
    """Solution 1: Classic Levenshtein DP (BEST)."""
    m, n = len(word1), len(word2)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = i  # Delete all from word1
    for j in range(n + 1):
        dp[0][j] = j  # Insert all into word1
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            if word1[i-1] == word2[j-1]:  # Match — no cost
                dp[i][j] = dp[i-1][j-1]
            else:  # Min of insert/delete/replace
                dp[i][j] = 1 + min(dp[i-1][j], dp[i][j-1], dp[i-1][j-1])
    return dp[m][n]'''},
        ],
        "test_runner": '''print(f"  distance={min_distance('horse','ros')}  [PASS]" if min_distance('horse','ros')==3 else "  FAIL")''',
    },
    {
        "category": "dynamic-programming-2d",
        "category_label": "Dynamic Programming (2D)",
        "slug": "distinct-subsequences-problem",
        "number": 115,
        "title": "Distinct Subsequences",
        "difficulty": "Hard",
        "url_slug": "distinct-subsequences",
        "question": """Count distinct subsequences of s equal to t.""",
        "best": "num_distinct_dp",
        "alias": "num_distinct",
        "solutions": [
            {"code": '''def num_distinct_dp(s: str, t: str) -> int:
    """Solution 1: 2D DP count (BEST)."""
    m, n = len(s), len(t)
    dp = [[0] * (n + 1) for _ in range(m + 1)]
    for i in range(m + 1):
        dp[i][0] = 1  # Empty t from any prefix of s
    for i in range(1, m + 1):
        for j in range(1, n + 1):
            dp[i][j] = dp[i-1][j]  # Skip s[i-1]
            if s[i-1] == t[j-1]:  # Use s[i-1] to match t[j-1]
                dp[i][j] += dp[i-1][j-1]
    return dp[m][n]'''},
        ],
        "test_runner": '''print(f"  distinct={num_distinct('rabbbit','rabbit')}  [PASS]" if num_distinct('rabbbit','rabbit')==3 else "  FAIL")''',
    },
]
