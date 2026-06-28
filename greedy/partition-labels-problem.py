"""
LeetCode #763 - Partition Labels
Difficulty: Medium
Category: Greedy
URL: https://leetcode.com/problems/partition-labels/

QUESTION:
    Partition string into max parts where each letter appears in at most one part.
"""

def partition_labels_greedy(s: str) -> list[int]:
    """
    Track last index per char

    Args:
        s: Input string.

    Returns:
        List of integers matching the problem output.
    """
    last = {c: i for i, c in enumerate(s)}  # Last occurrence
    end = 0  # Current partition must extend to end
    size = 0  # Current partition size
    result = []  # Partition sizes
    for i, c in enumerate(s):
        end = max(end, last[c])  # Extend boundary
        size += 1  # Count char in partition
        if i == end:  # Partition complete
            result.append(size)
            size = 0  # Reset for next
    return result


# Best solution alias — used when this file is run directly
partition_labels = partition_labels_greedy

if __name__ == "__main__":
    print("Running BEST solution: partition_labels_greedy\n")
    print(f"  parts={partition_labels('ababcbacadefegdehijhklij')}  [PASS]" if partition_labels('ababcbacadefegdehijhklij')==[9,7,8] else "  FAIL")
