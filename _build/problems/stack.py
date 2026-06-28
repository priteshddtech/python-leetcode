PROBLEMS = [
    {
        "category": "stack",
        "category_label": "Stack",
        "slug": "valid-parentheses-problem",
        "number": 20,
        "title": "Valid Parentheses",
        "difficulty": "Easy",
        "url_slug": "valid-parentheses",
        "question": """Given a string s containing '()[]{}', determine if the input string is valid.""",
        "best": "is_valid_stack",
        "alias": "is_valid",
        "solutions": [
            {"code": '''def is_valid_stack(s: str) -> bool:
    """Solution 1: Stack matching (BEST — O(n))."""
    stack = []  # Open brackets waiting for close
    pairs = {")": "(", "]": "[", "}": "{"}  # Close -> open map
    for c in s:  # Each character
        if c in pairs:  # Closing bracket
            if not stack or stack[-1] != pairs[c]:  # Mismatch or empty
                return False
            stack.pop()  # Matched pair
        else:  # Opening bracket
            stack.append(c)  # Push to stack
    return not stack  # Valid if all matched'''},
        ],
        "test_runner": '''tests = [("()", True), ("()[]{}", True), ("(]", False), ("([)]", False)]
for s, expected in tests:
    result = is_valid(s)
    status = "PASS" if result == expected else "FAIL"
    print(f"  s={s!r} -> {result}  [{status}]")''',
    },
    {
        "category": "stack",
        "category_label": "Stack",
        "slug": "min-stack-problem",
        "number": 155,
        "title": "Min Stack",
        "difficulty": "Medium",
        "url_slug": "min-stack",
        "question": """Design a stack that supports push, pop, top, and getMin in O(1).""",
        "best": "MinStack",
        "alias": "MinStack",
        "solutions": [
            {"code": '''class MinStack:
    """Solution 1: Two stacks — values + running min (BEST)."""

    def __init__(self):
        self.stack = []  # All values
        self.min_stack = []  # Min at each depth

    def push(self, val: int) -> None:
        self.stack.append(val)  # Push value
        if not self.min_stack or val <= self.min_stack[-1]:  # New min?
            self.min_stack.append(val)  # Track min at this level
        else:
            self.min_stack.append(self.min_stack[-1])  # Repeat current min

    def pop(self) -> None:
        self.stack.pop()  # Remove top value
        self.min_stack.pop()  # Remove parallel min

    def top(self) -> int:
        return self.stack[-1]  # Current top

    def getMin(self) -> int:
        return self.min_stack[-1]  # Min in O(1)'''},
        ],
        "test_runner": '''st = MinStack()
st.push(-2); st.push(0); st.push(-3)
print(f"  getMin={st.getMin()}  [PASS]" if st.getMin() == -3 else "  FAIL")
st.pop()
print(f"  top={st.top()}  [PASS]" if st.top() == 0 else "  FAIL")''',
    },
    {
        "category": "stack",
        "category_label": "Stack",
        "slug": "evaluate-reverse-polish-notation-problem",
        "number": 150,
        "title": "Evaluate Reverse Polish Notation",
        "difficulty": "Medium",
        "url_slug": "evaluate-reverse-polish-notation",
        "question": """Evaluate the value of an arithmetic expression in Reverse Polish Notation.""",
        "best": "eval_rpn_stack",
        "alias": "eval_rpn",
        "solutions": [
            {"code": '''def eval_rpn_stack(tokens: list[str]) -> int:
    """Solution 1: Stack evaluation (BEST)."""
    stack = []  # Operand stack
    ops = {"+", "-", "*", "/"}  # Operators
    for token in tokens:  # Left to right
        if token not in ops:  # Number
            stack.append(int(token))  # Push operand
        else:  # Apply operator to top two
            b, a = stack.pop(), stack.pop()  # Note order for - and /
            if token == "+":
                stack.append(a + b)
            elif token == "-":
                stack.append(a - b)
            elif token == "*":
                stack.append(a * b)
            else:
                stack.append(int(a / b))  # Truncate toward zero
    return stack[0]  # Final result'''},
        ],
        "test_runner": '''tests = [(["2","1","+", "3","*"], 9), (["4","13","5","/","+"], 6)]
for tokens, expected in tests:
    result = eval_rpn(tokens)
    status = "PASS" if result == expected else "FAIL"
    print(f"  tokens={tokens} -> {result}  [{status}]")''',
    },
    {
        "category": "stack",
        "category_label": "Stack",
        "slug": "generate-parentheses-problem",
        "number": 22,
        "title": "Generate Parentheses",
        "difficulty": "Medium",
        "url_slug": "generate-parentheses",
        "question": """Given n pairs of parentheses, generate all combinations of well-formed parentheses.""",
        "best": "generate_parenthesis_backtrack",
        "alias": "generate_parenthesis",
        "solutions": [
            {"code": '''def generate_parenthesis_backtrack(n: int) -> list[str]:
    """Solution 1: Backtracking with open/close counts (BEST)."""
    result = []  # All valid strings

    def backtrack(path: str, open_count: int, close_count: int) -> None:
        if len(path) == 2 * n:  # Complete string
            result.append(path)  # Save answer
            return
        if open_count < n:  # Can add '('
            backtrack(path + "(", open_count + 1, close_count)
        if close_count < open_count:  # Can add ')'
            backtrack(path + ")", open_count, close_count + 1)

    backtrack("", 0, 0)  # Start empty
    return result'''},
        ],
        "test_runner": '''result = sorted(generate_parenthesis(3))
expected = sorted(["((()))","(()())","(())()","()(())","()()()"])
print(f"  n=3 -> {len(result)} combos  [{'PASS' if result == expected else 'FAIL'}]")''',
    },
    {
        "category": "stack",
        "category_label": "Stack",
        "slug": "daily-temperatures-problem",
        "number": 739,
        "title": "Daily Temperatures",
        "difficulty": "Medium",
        "url_slug": "daily-temperatures",
        "question": """Return array answer where answer[i] is days until a warmer temperature.""",
        "best": "daily_temperatures_monotonic",
        "alias": "daily_temperatures",
        "solutions": [
            {"code": '''def daily_temperatures_brute(temperatures: list[int]) -> list[int]:
    """Solution 1: Nested loops — O(n²)."""
    n = len(temperatures)
    result = [0] * n
    for i in range(n):
        for j in range(i + 1, n):
            if temperatures[j] > temperatures[i]:
                result[i] = j - i
                break
    return result'''},
            {"code": '''def daily_temperatures_monotonic(temperatures: list[int]) -> list[int]:
    """Solution 2: Monotonic decreasing stack (BEST — O(n))."""
    n = len(temperatures)
    result = [0] * n  # Days to wait
    stack = []  # Indices with unresolved warmer day
    for i, temp in enumerate(temperatures):  # Process each day
        while stack and temperatures[stack[-1]] < temp:  # Warmer today
            prev = stack.pop()  # Previous cooler day resolved
            result[prev] = i - prev  # Days waited
        stack.append(i)  # Push current index
    return result'''},
        ],
        "test_runner": '''tests = [([73,74,75,71,69,72,76,73], [1,1,4,2,1,1,0,0])]
for temps, expected in tests:
    result = daily_temperatures(temps)
    status = "PASS" if result == expected else "FAIL"
    print(f"  temps={temps} -> {result}  [{status}]")''',
    },
    {
        "category": "stack",
        "category_label": "Stack",
        "slug": "car-fleet-problem",
        "number": 853,
        "title": "Car Fleet",
        "difficulty": "Medium",
        "url_slug": "car-fleet",
        "question": """Return number of car fleets that arrive at the destination.""",
        "best": "car_fleet_stack",
        "alias": "car_fleet",
        "solutions": [
            {"code": '''def car_fleet_stack(target: int, position: list[int], speed: list[int]) -> int:
    """Solution 1: Sort by position + monotonic stack of times (BEST)."""
    cars = sorted(zip(position, speed), reverse=True)  # Closest to target first
    stack = []  # Time to reach target for fleet leaders
    for pos, spd in cars:  # Process from target backward
        time = (target - pos) / spd  # Time this car needs
        if not stack or time > stack[-1]:  # Slower than fleet ahead → new fleet
            stack.append(time)
    return len(stack)  # Number of fleets'''},
        ],
        "test_runner": '''result = car_fleet(12, [10,8,0,5,3], [2,4,1,1,3])
print(f"  fleets={result}  [{'PASS' if result == 3 else 'FAIL'}]")''',
    },
    {
        "category": "stack",
        "category_label": "Stack",
        "slug": "largest-rectangle-in-histogram-problem",
        "number": 84,
        "title": "Largest Rectangle in Histogram",
        "difficulty": "Hard",
        "url_slug": "largest-rectangle-in-histogram",
        "question": """Return the area of the largest rectangle in the histogram.""",
        "best": "largest_rectangle_stack",
        "alias": "largest_rectangle_area",
        "solutions": [
            {"code": '''def largest_rectangle_stack(heights: list[int]) -> int:
    """Solution 1: Monotonic increasing stack (BEST — O(n))."""
    stack = []  # Bar indices with increasing heights
    best = 0  # Max area
    heights = heights + [0]  # Sentinel to flush stack
    for i, h in enumerate(heights):  # Each bar + sentinel
        while stack and heights[stack[-1]] > h:  # Current bar is shorter
            idx = stack.pop()  # Pop taller bar
            width = i if not stack else i - stack[-1] - 1  # Span width
            best = max(best, heights[idx] * width)  # Area using popped height
        stack.append(i)  # Push current index
    return best'''},
        ],
        "test_runner": '''tests = [([2,1,5,6,2,3], 10), ([2,4], 4)]
for h, expected in tests:
    result = largest_rectangle_area(h)
    status = "PASS" if result == expected else "FAIL"
    print(f"  heights={h} -> {result}  [{status}]")''',
    },
    {
        "category": "stack",
        "category_label": "Stack",
        "slug": "decode-string-problem",
        "number": 394,
        "title": "Decode String",
        "difficulty": "Medium",
        "url_slug": "decode-string",
        "question": """Decode string like '3[a2[c]]' into 'accaccacc'.""",
        "best": "decode_string_stack",
        "alias": "decode_string",
        "solutions": [
            {"code": '''def decode_string_stack(s: str) -> str:
    """Solution 1: Stack of (repeat, built string) (BEST)."""
    stack = []  # (repeat_count, current_string)
    num = 0  # Building repeat count
    cur = ""  # Current decoded segment
    for c in s:  # Scan encoded string
        if c.isdigit():  # Part of number
            num = num * 10 + int(c)
        elif c == "[":  # Start nested segment
            stack.append((num, cur))  # Save outer context
            num, cur = 0, ""  # Reset for inner
        elif c == "]":  # End nested segment
            repeat, prev = stack.pop()  # Restore outer
            cur = prev + cur * repeat  # Append repeated inner
        else:  # Letter
            cur += c  # Extend current string
    return cur'''},
        ],
        "test_runner": '''tests = [("3[a]2[bc]", "aaabcbc"), ("3[a2[c]]", "accaccacc")]
for s, expected in tests:
    result = decode_string(s)
    status = "PASS" if result == expected else "FAIL"
    print(f"  s={s!r} -> {result!r}  [{status}]")''',
    },
]
