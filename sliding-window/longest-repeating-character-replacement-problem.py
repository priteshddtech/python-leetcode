"""
LeetCode #424 - Longest Repeating Character Replacement
Difficulty: Medium
Category: Sliding Window
URL: https://leetcode.com/problems/longest-repeating-character-replacement/

QUESTION:
    Return length of longest substring containing same letter after at most k replacements.
"""

def character_replacement_sliding(s: str, k: int) -> int:
    """
    Sliding window + max freq

    Complexity: O(n)

    Args:
        s: Input string.
        k: Count or kth-element index.

    Returns:
        Integer result for the problem.
    """
    count = {}  # char -> frequency in window
    left = max_freq = best = 0  # Window and stats
    for right, c in enumerate(s):  # Expand right
        count[c] = count.get(c, 0) + 1  # Add char
        max_freq = max(max_freq, count[c])  # Dominant char count
        while (right - left + 1) - max_freq > k:  # Too many replacements needed
            count[s[left]] -= 1  # Shrink from left
            left += 1
        best = max(best, right - left + 1)  # Valid window length
    return best


# Best solution alias — used when this file is run directly
character_replacement = character_replacement_sliding

if __name__ == "__main__":
    print("Running BEST solution: character_replacement_sliding\n")
    tests = [("ABAB", 2, 4), ("AABABBA", 1, 4)]
    for s, k, expected in tests:
        result = character_replacement(s, k)
        status = "PASS" if result == expected else "FAIL"
        print(f"  s={s!r}, k={k} -> {result}  [{status}]")
