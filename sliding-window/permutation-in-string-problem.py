"""
LeetCode #567 - Permutation in String
Difficulty: Medium
Category: Sliding Window
URL: https://leetcode.com/problems/permutation-in-string/

QUESTION:
    Return true if s2 contains a permutation of s1.
"""

def check_inclusion_sliding(s1: str, s2: str) -> bool:
    """
    Fixed-size sliding window with counts

    Args:
        s1: S1 (str).
        s2: S2 (str).

    Returns:
        True if the condition holds; otherwise False.
    """
    if len(s1) > len(s2):  # s1 cannot fit
        return False
    need = [0] * 26  # Frequency needed from s1
    window = [0] * 26  # Current window counts
    for c in s1:  # Build need map
        need[ord(c) - ord("a")] += 1
    required = len(s1)  # Chars still needed to match frequencies
    left = 0  # Window start
    for right, c in enumerate(s2):  # Expand window
        idx = ord(c) - ord("a")
        window[idx] += 1  # Add char to window
        if window[idx] <= need[idx]:  # Still need this char type
            required -= 1
        if right - left + 1 > len(s1):  # Window too large — shrink
            left_c = s2[left]
            li = ord(left_c) - ord("a")
            if window[li] <= need[li]:  # Removing hurts match progress
                required += 1
            window[li] -= 1  # Remove left char
            left += 1
        if required == 0:  # Window matches permutation of s1
            return True
    return False


# Best solution alias — used when this file is run directly
check_inclusion = check_inclusion_sliding

if __name__ == "__main__":
    print("Running BEST solution: check_inclusion_sliding\n")
    tests = [("ab", "eidbaooo", True), ("ab", "eidboaoo", False)]
    for s1, s2, expected in tests:
        result = check_inclusion(s1, s2)
        status = "PASS" if result == expected else "FAIL"
        print(f"  s1={s1!r}, s2={s2!r} -> {result}  [{status}]")
