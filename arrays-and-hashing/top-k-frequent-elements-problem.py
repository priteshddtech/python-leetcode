"""
LeetCode #347 - Top K Frequent Elements
Difficulty: Medium
Category: Arrays & Hashing
URL: https://leetcode.com/problems/top-k-frequent-elements/

QUESTION:
    Return the k most frequent elements. Answer is guaranteed to be unique.
"""

def top_k_frequent_bucket(nums: list[int], k: int) -> list[int]:
    """
    Bucket sort by frequency

    Complexity: O(n)

    Args:
        nums: Input list of integers.
        k: Count or kth-element index.

    Returns:
        List of integers matching the problem output.
    """
    from collections import Counter
    count = Counter(nums)  # num -> frequency
    buckets = [[] for _ in range(len(nums) + 1)]  # index = frequency
    for num, freq in count.items():  # Place in bucket
        buckets[freq].append(num)
    result = []  # Collect top k
    for freq in range(len(buckets) - 1, 0, -1):  # High freq first
        for num in buckets[freq]:
            result.append(num)
            if len(result) == k:  # Got k elements
                return result
    return result

def top_k_frequent_heap(nums: list[int], k: int) -> list[int]:
    """
    Min-heap of size k

    Complexity: O(n log k)

    Args:
        nums: Input list of integers.
        k: Count or kth-element index.

    Returns:
        List of integers matching the problem output.
    """
    from collections import Counter
    import heapq
    count = Counter(nums)  # Frequency map
    return heapq.nlargest(k, count.keys(), key=count.get)  # k largest by freq


# Best solution alias — used when this file is run directly
top_k_frequent = top_k_frequent_heap

if __name__ == "__main__":
    print("Running BEST solution: top_k_frequent_heap\n")
    tests = [([1,1,1,2,2,3], 2, {1,2}), ([1], 1, {1})]
    for nums, k, expected in tests:
        result = set(top_k_frequent(nums, k))
        status = "PASS" if result == expected else "FAIL"
        print(f"  nums={nums}, k={k} -> {sorted(result)}  [{status}]")
