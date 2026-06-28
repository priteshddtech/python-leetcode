"""
LeetCode #295 - Find Median from Data Stream
Difficulty: Hard
Category: Heap / Priority Queue
URL: https://leetcode.com/problems/find-median-from-data-stream/

QUESTION:
    Design structure to find median of stream after each addNum.
"""

class MedianFinder:
    """
    Two heaps

    LeetCode design/data-structure implementation.
    """

    def __init__(self):
        """
        Initialize a new `MedianFinder` instance.

        Returns:
            None.
        """
        import heapq
        self.small = []  # Max heap (negated) — lower half
        self.large = []  # Min heap — upper half

    def addNum(self, num: int) -> None:
        """
        Solve 'Find Median from Data Stream' using the addNum approach.

        Args:
            num: Num (int).


        Note:
            Method of `MedianFinder`.
        """
        import heapq
        heapq.heappush(self.small, -num)  # Add to lower half
        heapq.heappush(self.large, -heapq.heappop(self.small))  # Balance: move max to upper
        if len(self.large) > len(self.small):  # Upper has more
            heapq.heappush(self.small, -heapq.heappop(self.large))  # Move min to lower

    def findMedian(self) -> float:
        """
        Solve 'Find Median from Data Stream' using the findMedian approach.

        Returns:
            Floating-point numeric result.

        Note:
            Method of `MedianFinder`.
        """
        if len(self.small) > len(self.large):  # Odd count
            return float(-self.small[0])
        return (-self.small[0] + self.large[0]) / 2.0


# Best solution alias — used when this file is run directly
MedianFinder = MedianFinder

if __name__ == "__main__":
    print("Running BEST solution: MedianFinder\n")
    mf = MedianFinder()
    mf.addNum(1); mf.addNum(2)
    print(f"  median={mf.findMedian()}  [PASS]" if mf.findMedian()==1.5 else "  FAIL")
