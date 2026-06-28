"""
LeetCode #215 - Kth Largest Element in an Array
Difficulty: Medium
Category: Heap / Priority Queue
URL: https://leetcode.com/problems/kth-largest-element-in-an-array/

QUESTION:
    Find the kth largest element in unsorted array.
"""

def find_kth_largest_sort(nums: list[int], k: int) -> int:
    """
    Sort descending

    Complexity: O(n log n)

    Args:
        nums: Input list of integers.
        k: Count or kth-element index.

    Returns:
        Integer result for the problem.
    """
    return sorted(nums, reverse=True)[k - 1]

def find_kth_largest_heap(nums: list[int], k: int) -> int:
    """
    Min-heap of size k

    Complexity: O(n log k)

    Args:
        nums: Input list of integers.
        k: Count or kth-element index.

    Returns:
        Integer result for the problem.
    """
    import heapq
    heap = nums[:k]  # First k elements
    heapq.heapify(heap)  # Min-heap
    for num in nums[k:]:  # Process rest
        if num > heap[0]:  # Larger than smallest in heap
            heapq.heapreplace(heap, num)  # Replace min
    return heap[0]  # kth largest


# Best solution alias — used when this file is run directly
find_kth_largest = find_kth_largest_heap

if __name__ == "__main__":
    print("Running BEST solution: find_kth_largest_heap\n")
    print(f"  kth=2 -> {find_kth_largest([3,2,1,5,6,4],2)}  [PASS]" if find_kth_largest([3,2,1,5,6,4],2)==5 else "  FAIL")
