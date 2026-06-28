"""
LeetCode #239 - Sliding Window Maximum
Difficulty: Hard
Category: Sliding Window
URL: https://leetcode.com/problems/sliding-window-maximum/

QUESTION:
    Return max value in each sliding window of size k.
"""

def max_sliding_window_heap(nums: list[int], k: int) -> list[int]:
    """
    Max heap with stale indices

    Complexity: O(n log n)

    Args:
        nums: Input list of integers.
        k: Count or kth-element index.

    Returns:
        List of integers matching the problem output.
    """
    import heapq
    heap = []  # (-value, index)
    result = []
    for i, num in enumerate(nums):
        heapq.heappush(heap, (-num, i))  # Push candidate
        if i >= k - 1:  # Window complete
            while heap[0][1] <= i - k:  # Remove out-of-window
                heapq.heappop(heap)
            result.append(-heap[0][0])  # Current max
    return result

def max_sliding_window_deque(nums: list[int], k: int) -> list[int]:
    """
    Monotonic deque

    Complexity: O(n)

    Args:
        nums: Input list of integers.
        k: Count or kth-element index.

    Returns:
        List of integers matching the problem output.
    """
    from collections import deque
    dq = deque()  # Indices of decreasing values
    result = []  # Max per window
    for i, num in enumerate(nums):  # Process each element
        while dq and dq[0] <= i - k:  # Remove expired index
            dq.popleft()
        while dq and nums[dq[-1]] <= num:  # Maintain decreasing deque
            dq.pop()
        dq.append(i)  # Add current index
        if i >= k - 1:  # Window ready
            result.append(nums[dq[0]])  # Front is max
    return result


# Best solution alias — used when this file is run directly
max_sliding_window = max_sliding_window_deque

if __name__ == "__main__":
    print("Running BEST solution: max_sliding_window_deque\n")
    tests = [([1,3,-1,-3,5,3,6,7], 3, [3,3,5,5,6,7]), ([1], 1, [1])]
    for nums, k, expected in tests:
        result = max_sliding_window(nums, k)
        status = "PASS" if result == expected else "FAIL"
        print(f"  nums={nums}, k={k} -> {result}  [{status}]")
