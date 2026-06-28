"""
LeetCode #394 - Decode String
Difficulty: Medium
Category: Stack
URL: https://leetcode.com/problems/decode-string/

QUESTION:
    Decode string like '3[a2[c]]' into 'accaccacc'.
"""

def decode_string_stack(s: str) -> str:
    """
    Stack of (repeat, built string)

    Args:
        s: Input string.

    Returns:
        String result for the problem.
    """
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
    return cur


# Best solution alias — used when this file is run directly
decode_string = decode_string_stack

if __name__ == "__main__":
    print("Running BEST solution: decode_string_stack\n")
    tests = [("3[a]2[bc]", "aaabcbc"), ("3[a2[c]]", "accaccacc")]
    for s, expected in tests:
        result = decode_string(s)
        status = "PASS" if result == expected else "FAIL"
        print(f"  s={s!r} -> {result!r}  [{status}]")
