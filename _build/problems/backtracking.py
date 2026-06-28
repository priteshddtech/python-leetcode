PROBLEMS = [
    {
        "category": "backtracking",
        "category_label": "Backtracking",
        "slug": "subsets-problem",
        "number": 78,
        "title": "Subsets",
        "difficulty": "Medium",
        "url_slug": "subsets",
        "question": """Return all possible subsets (power set) of distinct integers.""",
        "best": "subsets_backtrack",
        "alias": "subsets",
        "solutions": [
            {"code": '''def subsets_backtrack(nums: list[int]) -> list[list[int]]:
    """Solution 1: Backtracking include/exclude (BEST)."""
    result = []  # All subsets

    def backtrack(start, path):
        result.append(path[:])  # Copy current subset
        for i in range(start, len(nums)):  # Choose next element
            path.append(nums[i])  # Include nums[i]
            backtrack(i + 1, path)  # Explore further
            path.pop()  # Backtrack

    backtrack(0, [])
    return result'''},
        ],
        "test_runner": '''result = sorted([sorted(s) for s in subsets([1,2,3])])
expected = sorted([sorted(s) for s in [[],[1],[2],[1,2],[3],[1,3],[2,3],[1,2,3]]])
print(f"  subsets ok  [{'PASS' if result==expected else 'FAIL'}]")''',
    },
    {
        "category": "backtracking",
        "category_label": "Backtracking",
        "slug": "combination-sum-problem",
        "number": 39,
        "title": "Combination Sum",
        "difficulty": "Medium",
        "url_slug": "combination-sum",
        "question": """Find all unique combinations where candidates sum to target (reuse allowed).""",
        "best": "combination_sum_backtrack",
        "alias": "combination_sum",
        "solutions": [
            {"code": '''def combination_sum_backtrack(candidates: list[int], target: int) -> list[list[int]]:
    """Solution 1: Backtracking with reuse (BEST)."""
    result = []  # Valid combinations

    def backtrack(start, remain, path):
        if remain == 0:  # Exact sum
            result.append(path[:])
            return
        if remain < 0:
            return
        for i in range(start, len(candidates)):  # Avoid duplicate combos
            path.append(candidates[i])
            backtrack(i, remain - candidates[i], path)  # Reuse same index
            path.pop()

    backtrack(0, target, [])
    return result'''},
        ],
        "test_runner": '''result = sorted([sorted(c) for c in combination_sum([2,3,6,7], 7)])
print(f"  combos={result}  [PASS]" if result == [[2,2,3],[7]] else "  FAIL")''',
    },
    {
        "category": "backtracking",
        "category_label": "Backtracking",
        "slug": "permutations-problem",
        "number": 46,
        "title": "Permutations",
        "difficulty": "Medium",
        "url_slug": "permutations",
        "question": """Return all permutations of distinct integers.""",
        "best": "permute_backtrack",
        "alias": "permute",
        "solutions": [
            {"code": '''def permute_backtrack(nums: list[int]) -> list[list[int]]:
    """Solution 1: Backtracking with used set (BEST)."""
    result = []  # All permutations

    def backtrack(path, used):
        if len(path) == len(nums):  # Full permutation
            result.append(path[:])
            return
        for i, num in enumerate(nums):
            if used[i]:  # Already in path
                continue
            used[i] = True  # Choose nums[i]
            path.append(num)
            backtrack(path, used)
            path.pop()  # Undo choice
            used[i] = False

    backtrack([], [False] * len(nums))
    return result'''},
        ],
        "test_runner": '''result = sorted([tuple(p) for p in permute([1,2,3])])
print(f"  perms count={len(result)}  [{'PASS' if len(result)==6 else 'FAIL'}]")''',
    },
    {
        "category": "backtracking",
        "category_label": "Backtracking",
        "slug": "subsets-ii-problem",
        "number": 90,
        "title": "Subsets II",
        "difficulty": "Medium",
        "url_slug": "subsets-ii",
        "question": """Return all unique subsets with possible duplicate integers.""",
        "best": "subsets_with_dup",
        "alias": "subsets_with_dup",
        "solutions": [
            {"code": '''def subsets_with_dup(nums: list[int]) -> list[list[int]]:
    """Solution 1: Sort + skip duplicates (BEST)."""
    nums.sort()  # Group duplicates
    result = []

    def backtrack(start, path):
        result.append(path[:])
        for i in range(start, len(nums)):
            if i > start and nums[i] == nums[i - 1]:  # Skip duplicate branch
                continue
            path.append(nums[i])
            backtrack(i + 1, path)
            path.pop()

    backtrack(0, [])
    return result'''},
        ],
        "test_runner": '''result = sorted([tuple(s) for s in subsets_with_dup([1,2,2])])
print(f"  subsets count={len(result)}  [{'PASS' if len(result)==6 else 'FAIL'}]")''',
    },
    {
        "category": "backtracking",
        "category_label": "Backtracking",
        "slug": "combination-sum-ii-problem",
        "number": 40,
        "title": "Combination Sum II",
        "difficulty": "Medium",
        "url_slug": "combination-sum-ii",
        "question": """Combinations summing to target; each candidate used once; duplicates in input.""",
        "best": "combination_sum2",
        "alias": "combination_sum2",
        "solutions": [
            {"code": '''def combination_sum2(candidates: list[int], target: int) -> list[list[int]]:
    """Solution 1: Sort + backtrack skip dupes (BEST)."""
    candidates.sort()
    result = []

    def backtrack(start, remain, path):
        if remain == 0:
            result.append(path[:])
            return
        for i in range(start, len(candidates)):
            if i > start and candidates[i] == candidates[i - 1]:
                continue
            if candidates[i] > remain:
                break
            path.append(candidates[i])
            backtrack(i + 1, remain - candidates[i], path)
            path.pop()

    backtrack(0, target, [])
    return result'''},
        ],
        "test_runner": '''result = sorted([sorted(c) for c in combination_sum2([10,1,2,7,6,1,5], 8)])
print(f"  combos={result}  [PASS]" if result == [[1,1,6],[1,2,5],[1,7],[2,6]] else "  FAIL")''',
    },
    {
        "category": "backtracking",
        "category_label": "Backtracking",
        "slug": "word-search-problem",
        "number": 79,
        "title": "Word Search",
        "difficulty": "Medium",
        "url_slug": "word-search",
        "question": """Return true if word exists in grid by adjacent cell paths.""",
        "best": "exist_backtrack",
        "alias": "exist",
        "solutions": [
            {"code": '''def exist_backtrack(board: list[list[str]], word: str) -> bool:
    """Solution 1: DFS backtracking from each cell (BEST)."""
    rows, cols = len(board), len(board[0])

    def dfs(r, c, i):
        if i == len(word):  # All chars matched
            return True
        if r < 0 or c < 0 or r >= rows or c >= cols or board[r][c] != word[i]:
            return False
        temp = board[r][c]  # Save cell
        board[r][c] = "#"  # Mark visited
        found = any(dfs(r+dr, c+dc, i+1) for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)))
        board[r][c] = temp  # Restore
        return found

    return any(dfs(r, c, 0) for r in range(rows) for c in range(cols))'''},
        ],
        "test_runner": '''board = [["A","B","C","E"],["S","F","C","S"],["A","D","E","E"]]
print(f"  exist ABCCED={exist(board,'ABCCED')}  [PASS]" if exist(board,'ABCCED') else "  FAIL")''',
    },
    {
        "category": "backtracking",
        "category_label": "Backtracking",
        "slug": "palindrome-partitioning-problem",
        "number": 131,
        "title": "Palindrome Partitioning",
        "difficulty": "Medium",
        "url_slug": "palindrome-partitioning",
        "question": """Partition s so every substring is a palindrome; return all partitions.""",
        "best": "partition_backtrack",
        "alias": "partition",
        "solutions": [
            {"code": '''def partition_backtrack(s: str) -> list[list[str]]:
    """Solution 1: Backtrack with palindrome check (BEST)."""
    result = []  # All partitions

    def is_pal(sub):
        return sub == sub[::-1]

    def backtrack(start, path):
        if start == len(s):  # Used whole string
            result.append(path[:])
            return
        for end in range(start + 1, len(s) + 1):  # Try cuts
            piece = s[start:end]
            if is_pal(piece):  # Valid palindrome piece
                path.append(piece)
                backtrack(end, path)
                path.pop()

    backtrack(0, [])
    return result'''},
        ],
        "test_runner": '''result = partition("aab")
print(f"  partitions={result}  [PASS]" if result == [["a","a","b"],["aa","b"]] else "  FAIL")''',
    },
    {
        "category": "backtracking",
        "category_label": "Backtracking",
        "slug": "letter-combinations-of-phone-number-problem",
        "number": 17,
        "title": "Letter Combinations of a Phone Number",
        "difficulty": "Medium",
        "url_slug": "letter-combinations-of-a-phone-number",
        "question": """Return all letter combinations from phone digit string.""",
        "best": "letter_combinations_backtrack",
        "alias": "letter_combinations",
        "solutions": [
            {"code": '''def letter_combinations_backtrack(digits: str) -> list[str]:
    """Solution 1: Backtracking over digit mappings (BEST)."""
    if not digits:
        return []
    mapping = {"2":"abc","3":"def","4":"ghi","5":"jkl","6":"mno","7":"pqrs","8":"tuv","9":"wxyz"}
    result = []

    def backtrack(i, path):
        if i == len(digits):  # Built full combo
            result.append("".join(path))
            return
        for c in mapping[digits[i]]:  # Each letter for digit i
            path.append(c)
            backtrack(i + 1, path)
            path.pop()

    backtrack(0, [])
    return result'''},
        ],
        "test_runner": '''result = sorted(letter_combinations("23"))
print(f"  combos={result}  [PASS]" if result == ["ad","ae","af","bd","be","bf","cd","ce","cf"] else "  FAIL")''',
    },
    {
        "category": "backtracking",
        "category_label": "Backtracking",
        "slug": "n-queens-problem",
        "number": 51,
        "title": "N Queens",
        "difficulty": "Hard",
        "url_slug": "n-queens",
        "question": """Place n queens on n×n board so no two attack each other.""",
        "best": "solve_n_queens",
        "alias": "solve_n_queens",
        "solutions": [
            {"code": '''def solve_n_queens(n: int) -> list[list[str]]:
    """Solution 1: Backtracking with column/diag sets (BEST)."""
    result = []  # Board configurations
    cols, diag1, diag2 = set(), set(), set()  # Occupied tracks
    board = [["."] * n for _ in range(n)]  # Mutable board

    def backtrack(row):
        if row == n:  # All rows placed
            result.append(["".join(r) for r in board])
            return
        for col in range(n):  # Try each column
            d1, d2 = row - col, row + col  # Diagonal keys
            if col in cols or d1 in diag1 or d2 in diag2:
                continue
            cols.add(col); diag1.add(d1); diag2.add(d2)  # Place queen
            board[row][col] = "Q"
            backtrack(row + 1)
            board[row][col] = "."  # Remove queen
            cols.remove(col); diag1.remove(d1); diag2.remove(d2)

    backtrack(0)
    return result'''},
        ],
        "test_runner": '''result = solve_n_queens(4)
print(f"  n=4 solutions={len(result)}  [{'PASS' if len(result)==2 else 'FAIL'}]")''',
    },
]
