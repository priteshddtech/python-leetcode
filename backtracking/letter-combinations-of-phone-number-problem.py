"""
LeetCode #17 - Letter Combinations of a Phone Number
Difficulty: Medium
Category: Backtracking
URL: https://leetcode.com/problems/letter-combinations-of-a-phone-number/

QUESTION:
    Return all letter combinations from phone digit string.
"""

def letter_combinations_backtrack(digits: str) -> list[str]:
    """
    Backtracking over digit mappings

    Args:
        digits: Phone digit string (2-9).

    Returns:
        List of strings matching the problem output.
    """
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
    return result


# Best solution alias — used when this file is run directly
letter_combinations = letter_combinations_backtrack

if __name__ == "__main__":
    print("Running BEST solution: letter_combinations_backtrack\n")
    result = sorted(letter_combinations("23"))
    print(f"  combos={result}  [PASS]" if result == ["ad","ae","af","bd","be","bf","cd","ce","cf"] else "  FAIL")
