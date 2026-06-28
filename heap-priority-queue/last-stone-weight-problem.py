"""
LeetCode #1046 - Last Stone Weight
Difficulty: Easy
Category: Heap / Priority Queue
URL: https://leetcode.com/problems/last-stone-weight/

QUESTION:
    Smash two heaviest stones repeatedly; return last weight or 0.
"""

def last_stone_weight_heap(stones: list[int]) -> int:
    """
    Max-heap simulation

    Args:
        stones: Stones (list[int]).

    Returns:
        Integer result for the problem.
    """
    import heapq
    heap = [-s for s in stones]  # Negate for max-heap
    heapq.heapify(heap)
    while len(heap) > 1:  # While at least two stones
        a = -heapq.heappop(heap)  # Heaviest
        b = -heapq.heappop(heap)  # Second heaviest
        if a != b:  # Smash difference survives
            heapq.heappush(heap, -(a - b))
    return -heap[0] if heap else 0  # Last stone or none


# Best solution alias — used when this file is run directly
last_stone_weight = last_stone_weight_heap

if __name__ == "__main__":
    print("Running BEST solution: last_stone_weight_heap\n")
    print(f"  last={last_stone_weight([2,7,4,1,8,1])}  [PASS]" if last_stone_weight([2,7,4,1,8,1])==1 else "  FAIL")
