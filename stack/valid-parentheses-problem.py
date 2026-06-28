"""
LeetCode #20 - Valid Parentheses
Difficulty: Easy
Category: Stack
URL: https://leetcode.com/problems/valid-parentheses/

QUESTION:
    Given a string s containing '()[]{}', determine if the input string is valid.
"""

def is_valid_stack(s: str) -> bool:
    """
    Stack matching

    Complexity: O(n)

    Args:
        s: Input string.

    Returns:
        True if the condition holds; otherwise False.
    """
    stack = []  # Open brackets waiting for close
    pairs = {")": "(", "]": "[", "}": "{"}  # Close -> open map
    for c in s:  # Each character
        if c in pairs:  # Closing bracket
            if not stack or stack[-1] != pairs[c]:  # Mismatch or empty
                return False
            stack.pop()  # Matched pair
        else:  # Opening bracket
            stack.append(c)  # Push to stack
    return not stack  # Valid if all matched


# Best solution alias — used when this file is run directly
is_valid = is_valid_stack

if __name__ == "__main__":
    print("Running BEST solution: is_valid_stack\n")
    tests = [("()", True), ("()[]{}", True), ("(]", False), ("([)]", False)]
    for s, expected in tests:
        result = is_valid(s)
        status = "PASS" if result == expected else "FAIL"
        print(f"  s={s!r} -> {result}  [{status}]")
