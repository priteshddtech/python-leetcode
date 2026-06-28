"""
LeetCode #981 - Time Based Key-Value Store
Difficulty: Medium
Category: Binary Search
URL: https://leetcode.com/problems/time-based-key-value-store/

QUESTION:
    Design a time-based key-value store with get(key, timestamp).
"""

class TimeMap:
    """
    Hash map + binary search on timestamps

    LeetCode design/data-structure implementation.
    """

    def __init__(self):
        """
        Initialize a new `TimeMap` instance.

        Returns:
            None.
        """
        self.store = {}  # key -> list of (timestamp, value)

    def set(self, key: str, value: str, timestamp: int) -> None:
        """
        Solve 'Time Based Key-Value Store' using the set approach.

        Args:
            key: Key for lookup or storage.
            value: Value associated with a key.
            timestamp: Timestamp for time-based operations.


        Note:
            Method of `TimeMap`.
        """
        if key not in self.store:
            self.store[key] = []  # Init history
        self.store[key].append((timestamp, value))  # Append in order

    def get(self, key: str, timestamp: int) -> str:
        """
        Solve 'Time Based Key-Value Store' using the get approach.

        Args:
            key: Key for lookup or storage.
            timestamp: Timestamp for time-based operations.

        Returns:
            String result for the problem.

        Note:
            Method of `TimeMap`.
        """
        if key not in self.store:
            return ""
        entries = self.store[key]  # Sorted by time
        left, right = 0, len(entries) - 1
        result = ""  # Best value at or before timestamp
        while left <= right:
            mid = (left + right) // 2
            t, val = entries[mid]
            if t <= timestamp:  # Valid candidate
                result = val  # Keep latest valid
                left = mid + 1  # Search newer
            else:
                right = mid - 1
        return result


# Best solution alias — used when this file is run directly
TimeMap = TimeMap

if __name__ == "__main__":
    print("Running BEST solution: TimeMap\n")
    tm = TimeMap()
    tm.set("foo", "bar", 1)
    print(f"  get(foo,1)={tm.get('foo',1)!r}  [PASS]" if tm.get("foo", 1) == "bar" else "  FAIL")
    tm.set("foo", "bar2", 4)
    print(f"  get(foo,3)={tm.get('foo',3)!r}  [PASS]" if tm.get("foo", 3) == "bar" else "  FAIL")
