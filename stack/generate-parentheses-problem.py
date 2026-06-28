"""
LeetCode #22 - Generate Parentheses
Difficulty: Medium
Category: Stack
URL: https://leetcode.com/problems/generate-parentheses/

QUESTION:
    Given n pairs of parentheses, generate all combinations of well-formed parentheses.
"""

def generate_parenthesis_backtrack(n: int) -> list[str]:
    """
    Backtracking with open/close counts

    Args:
        n: Size or count parameter.

    Returns:
        List of strings matching the problem output.
    """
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
    return result


# Best solution alias — used when this file is run directly
generate_parenthesis = generate_parenthesis_backtrack

if __name__ == "__main__":
    print("Running BEST solution: generate_parenthesis_backtrack\n")
    result = sorted(generate_parenthesis(3))
    expected = sorted(["((()))","(()())","(())()","()(())","()()()"])
    print(f"  n=3 -> {len(result)} combos  [{'PASS' if result == expected else 'FAIL'}]")
