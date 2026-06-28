"""
LeetCode #125 - Valid Palindrome
Difficulty: Easy
Category: Two Pointers
URL: https://leetcode.com/problems/valid-palindrome/

QUESTION:
    Given a string s, return true if it is a palindrome after converting to lowercase and removing non-alphanumeric.
"""

def is_palindrome_reverse(s: str) -> bool:
    """
    Filter + reverse compare

    Args:
        s: Input string.

    Returns:
        True if the condition holds; otherwise False.
    """
    cleaned = "".join(c.lower() for c in s if c.isalnum())  # Keep alnum only
    return cleaned == cleaned[::-1]  # Compare with reverse

def is_palindrome_two_pointers(s: str) -> bool:
    """
    Two pointers

    Complexity: O(n), O(1)

    Args:
        s: Input string.

    Returns:
        True if the condition holds; otherwise False.
    """
    left, right = 0, len(s) - 1  # Start at both ends
    while left < right:  # Move inward
        while left < right and not s[left].isalnum():  # Skip left non-alnum
            left += 1
        while left < right and not s[right].isalnum():  # Skip right non-alnum
            right -= 1
        if s[left].lower() != s[right].lower():  # Mismatch
            return False
        left += 1  # Shrink window
        right -= 1
    return True


# Best solution alias — used when this file is run directly
is_palindrome = is_palindrome_two_pointers

if __name__ == "__main__":
    print("Running BEST solution: is_palindrome_two_pointers\n")
    tests = [("A man, a plan, a canal: Panama", True), ("race a car", False), (" ", True)]
    for s, expected in tests:
        result = is_palindrome(s)
        status = "PASS" if result == expected else "FAIL"
        print(f"  s={s!r} -> {result}  [{status}]")
