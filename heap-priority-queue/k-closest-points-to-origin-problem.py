"""
LeetCode #973 - K Closest Points to Origin
Difficulty: Medium
Category: Heap / Priority Queue
URL: https://leetcode.com/problems/k-closest-points-to-origin/

QUESTION:
    Return k points closest to origin (0,0).
"""

def k_closest_sort(points: list[list[int]], k: int) -> list[list[int]]:
    """
    Sort by distance

    Complexity: O(n log n)

    Args:
        points: List of [x, y] coordinate pairs.
        k: Count or kth-element index.

    Returns:
        List of integer lists (combinations, intervals, etc.).
    """
    return sorted(points, key=lambda p: p[0]*p[0] + p[1]*p[1])[:k]

def k_closest_heap(points: list[list[int]], k: int) -> list[list[int]]:
    """
    Max-heap of size k

    Complexity: O(n log k)

    Args:
        points: List of [x, y] coordinate pairs.
        k: Count or kth-element index.

    Returns:
        List of integer lists (combinations, intervals, etc.).
    """
    import heapq
    heap = []  # (-dist, point)
    for x, y in points:
        dist = x*x + y*y
        heapq.heappush(heap, (-dist, [x, y]))
        if len(heap) > k:
            heapq.heappop(heap)  # Remove farthest
    return [p for _, p in heap]


# Best solution alias — used when this file is run directly
k_closest = k_closest_heap

if __name__ == "__main__":
    print("Running BEST solution: k_closest_heap\n")
    result = k_closest([[1,3],[-2,2]], 1)
    print(f"  closest={result}  [PASS]" if result == [[-2,2]] else "  FAIL")
