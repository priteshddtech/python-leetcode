"""
LeetCode #76 - Minimum Window Substring
Difficulty: Hard
Category: Sliding Window
URL: https://leetcode.com/problems/minimum-window-substring/

QUESTION:
    Return the minimum window in s that contains all characters of t.
"""

def min_window_sliding(s: str, t: str) -> str:
    """
    Expand/shrink sliding window

    Complexity: O(n)

    Args:
        s: Input string.
        t: Second input string.

    Returns:
        String result for the problem.
    """
    if not t or not s:
        return ""
    need = {}  # Required char counts from t
    for c in t:
        need[c] = need.get(c, 0) + 1
    missing = len(t)  # Chars still needed in window
    left = start = best_len = 0  # Window and best answer
    for right, c in enumerate(s):  # Expand right
        if c in need:  # Relevant char
            if need[c] > 0:  # Still needed
                missing -= 1
            need[c] -= 1  # Use one from need
        while missing == 0:  # Valid window — try shrink
            if best_len == 0 or right - left + 1 < best_len:  # Smaller found
                best_len = right - left + 1
                start = left
            left_c = s[left]
            if left_c in need:  # Removing may break validity
                need[left_c] += 1
                if need[left_c] > 0:
                    missing += 1
            left += 1
    return s[start : start + best_len] if best_len else ""


# Best solution alias — used when this file is run directly
min_window = min_window_sliding

if __name__ == "__main__":
    print("Running BEST solution: min_window_sliding\n")
    tests = [("ADOBECODEBANC", "ABC", "BANC"), ("a", "a", "a"), ("a", "aa", "")]
    for s, t, expected in tests:
        result = min_window(s, t)
        status = "PASS" if result == expected else "FAIL"
        print(f"  s={s!r}, t={t!r} -> {result!r}  [{status}]")
