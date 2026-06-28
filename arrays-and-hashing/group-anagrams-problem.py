"""
LeetCode #49 - Group Anagrams
Difficulty: Medium
Category: Arrays & Hashing
URL: https://leetcode.com/problems/group-anagrams/

QUESTION:
    Given an array of strings, group the anagrams together.
"""

def group_anagrams_count_key(strs: list[str]) -> list[list[str]]:
    """
    Use 26-letter count tuple as hash key

    Args:
        strs: List of strings to process.

    Returns:
        List of string lists.
    """
    from collections import defaultdict
    groups = defaultdict(list)  # key -> list of words
    for word in strs:  # Each word
        key = [0] * 26  # Frequency of a-z
        for c in word:  # Count letters
            key[ord(c) - ord("a")] += 1
        groups[tuple(key)].append(word)  # Group by signature
    return list(groups.values())

def group_anagrams_sort_key(strs: list[str]) -> list[list[str]]:
    """
    Sorted string as key

    Args:
        strs: List of strings to process.

    Returns:
        List of string lists.
    """
    from collections import defaultdict
    groups = defaultdict(list)  # sorted chars -> words
    for word in strs:  # Each input string
        key = tuple(sorted(word))  # Anagrams share sorted form
        groups[key].append(word)  # Add to bucket
    return list(groups.values())


# Best solution alias — used when this file is run directly
group_anagrams = group_anagrams_sort_key

if __name__ == "__main__":
    print("Running BEST solution: group_anagrams_sort_key\n")
    result = group_anagrams(["eat", "tea", "tan", "ate", "nat", "bat"])
    normalized = sorted([sorted(g) for g in result])
    expected = sorted([sorted(g) for g in [["bat"], ["nat", "tan"], ["ate", "eat", "tea"]]])
    print(f"  result groups={normalized}  [{'PASS' if normalized == expected else 'FAIL'}]")
