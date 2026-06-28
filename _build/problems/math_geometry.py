PROBLEMS = [
    {
        "category": "math-and-geometry",
        "category_label": "Math & Geometry",
        "slug": "rotate-image-problem",
        "number": 48,
        "title": "Rotate Image",
        "difficulty": "Medium",
        "url_slug": "rotate-image",
        "question": """Rotate n×n matrix 90 degrees clockwise in-place.""",
        "best": "rotate_transpose_reverse",
        "alias": "rotate",
        "solutions": [
            {"code": '''def rotate_transpose_reverse(matrix: list[list[int]]) -> None:
    """Solution 1: Transpose + reverse rows (BEST)."""
    n = len(matrix)
    for i in range(n):  # Transpose
        for j in range(i + 1, n):
            matrix[i][j], matrix[j][i] = matrix[j][i], matrix[i][j]
    for row in matrix:  # Reverse each row
        row.reverse()'''},
        ],
        "test_runner": '''m = [[1,2,3],[4,5,6],[7,8,9]]
rotate(m)
print(f"  rotated top-left={m[0][0]}  [PASS]" if m[0]==[7,4,1] else "  FAIL")''',
    },
    {
        "category": "math-and-geometry",
        "category_label": "Math & Geometry",
        "slug": "spiral-matrix-problem",
        "number": 54,
        "title": "Spiral Matrix",
        "difficulty": "Medium",
        "url_slug": "spiral-matrix",
        "question": """Return all matrix elements in spiral order.""",
        "best": "spiral_order_bounds",
        "alias": "spiral_order",
        "solutions": [
            {"code": '''def spiral_order_bounds(matrix: list[list[int]]) -> list[int]:
    """Solution 1: Shrink bounds each lap (BEST)."""
    result = []  # Spiral output
    top, bottom = 0, len(matrix) - 1  # Row bounds
    left, right = 0, len(matrix[0]) - 1  # Col bounds
    while top <= bottom and left <= right:  # While region exists
        for c in range(left, right + 1):  # Top row left→right
            result.append(matrix[top][c])
        top += 1
        for r in range(top, bottom + 1):  # Right col top→bottom
            result.append(matrix[r][right])
        right -= 1
        if top <= bottom:  # Bottom row right→left
            for c in range(right, left - 1, -1):
                result.append(matrix[bottom][c])
            bottom -= 1
        if left <= right:  # Left col bottom→top
            for r in range(bottom, top - 1, -1):
                result.append(matrix[r][left])
            left += 1
    return result'''},
        ],
        "test_runner": '''print(f"  spiral={spiral_order([[1,2,3],[4,5,6],[7,8,9]])}  [PASS]" if spiral_order([[1,2,3],[4,5,6],[7,8,9]])==[1,2,3,6,9,8,7,4,5] else "  FAIL")''',
    },
    {
        "category": "math-and-geometry",
        "category_label": "Math & Geometry",
        "slug": "set-matrix-zeroes-problem",
        "number": 73,
        "title": "Set Matrix Zeroes",
        "difficulty": "Medium",
        "url_slug": "set-matrix-zeroes",
        "question": """If element is 0, set entire row and column to 0 in-place.""",
        "best": "set_zeroes_markers",
        "alias": "set_zeroes",
        "solutions": [
            {"code": '''def set_zeroes_markers(matrix: list[list[int]]) -> None:
    """Solution 1: Use first row/col as markers (BEST — O(1) extra)."""
    rows, cols = len(matrix), len(matrix[0])
    first_row_zero = any(matrix[0][c] == 0 for c in range(cols))  # Row 0 has zero
    first_col_zero = any(matrix[r][0] == 0 for r in range(rows))  # Col 0 has zero
    for r in range(1, rows):  # Mark rows/cols using row0/col0
        for c in range(1, cols):
            if matrix[r][c] == 0:
                matrix[r][0] = matrix[0][c] = 0
    for r in range(1, rows):  # Zero cells from markers
        for c in range(1, cols):
            if matrix[r][0] == 0 or matrix[0][c] == 0:
                matrix[r][c] = 0
    if first_row_zero:  # Zero first row last
        for c in range(cols):
            matrix[0][c] = 0
    if first_col_zero:  # Zero first col last
        for r in range(rows):
            matrix[r][0] = 0'''},
        ],
        "test_runner": '''m = [[1,1,1],[1,0,1],[1,1,1]]
set_zeroes(m)
print(f"  zeroed={m[1]}  [PASS]" if m[1]==[0,0,0] else "  FAIL")''',
    },
    {
        "category": "math-and-geometry",
        "category_label": "Math & Geometry",
        "slug": "happy-number-problem",
        "number": 202,
        "title": "Happy Number",
        "difficulty": "Easy",
        "url_slug": "happy-number",
        "question": """Replace n by sum of squares of digits until 1 (happy) or loop.""",
        "best": "is_happy_floyd",
        "alias": "is_happy",
        "solutions": [
            {"code": '''def is_happy_floyd(n: int) -> bool:
    """Solution 1: Floyd cycle detection on digit-square sum (BEST)."""
    def next_num(x):
        return sum(int(d) ** 2 for d in str(x))  # Sum of squared digits

    slow = fast = n  # Cycle detection
    while True:
        slow = next_num(slow)
        fast = next_num(next_num(fast))
        if slow == 1:  # Reached happy number
            return True
        if slow == fast:  # Cycle without reaching 1
            return False'''},
        ],
        "test_runner": '''print(f"  happy 19={is_happy(19)}  [PASS]" if is_happy(19) else "  FAIL")
print(f"  unhappy 2={not is_happy(2)}  [PASS]" if not is_happy(2) else "  FAIL")''',
    },
]
