"""
LeetCode #146 - LRU Cache
Difficulty: Medium
Category: Linked List
URL: https://leetcode.com/problems/lru-cache/

QUESTION:
    Design LRU cache with get and put in O(1).
"""

class ListNode:
    """
    Singly linked list node used by linked-list problems.
    """
    def __init__(self, val=0, next=None):
        """
        Initialize a new `ListNode` instance.

        Args:
            val: Node value for a linked-list or tree node.
            next: Reference to the next linked-list node.

        Returns:
            None.
        """
        self.val = val
        self.next = next


def _list_to_linked(values: list[int]) -> ListNode:
    """
    Build a linked list from a Python list of values.

    Args:
        values: Sequence of values used to construct the structure.

    Returns:
        Head node of the resulting linked list.
    """
    dummy = ListNode(0)
    cur = dummy
    for v in values:
        cur.next = ListNode(v)
        cur = cur.next
    return dummy.next


def _linked_to_list(head: ListNode) -> list[int]:
    """
    Convert a linked list into a Python list of values.

    Args:
        head: Head node of a linked list.

    Returns:
        List of integers matching the problem output.
    """
    out = []
    while head:
        out.append(head.val)
        head = head.next
    return out

class LRUCache:
    """
    OrderedDict

    Complexity: O(1)

    LeetCode design/data-structure implementation.
    """

    def __init__(self, capacity: int):
        """
        Initialize a new `LRUCache` instance.

        Args:
            capacity: Maximum storage capacity.

        Returns:
            None.
        """
        from collections import OrderedDict
        self.capacity = capacity  # Max items
        self.cache = OrderedDict()  # key -> value, LRU order

    def get(self, key: int) -> int:
        """
        Solve 'LRU Cache' using the get approach.

        Args:
            key: Key for lookup or storage.

        Returns:
            Integer result for the problem.

        Note:
            Method of `LRUCache`.
        """
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)  # Mark as recently used
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        """
        Solve 'LRU Cache' using the put approach.

        Args:
            key: Key for lookup or storage.
            value: Value associated with a key.


        Note:
            Method of `LRUCache`.
        """
        if key in self.cache:
            self.cache.move_to_end(key)  # Refresh usage
        self.cache[key] = value
        if len(self.cache) > self.capacity:  # Evict LRU
            self.cache.popitem(last=False)


# Best solution alias — used when this file is run directly
LRUCache = LRUCache

if __name__ == "__main__":
    print("Running BEST solution: LRUCache\n")
    cache = LRUCache(2)
    cache.put(1, 1); cache.put(2, 2)
    print(f"  get(1)={cache.get(1)}  [PASS]" if cache.get(1) == 1 else "  FAIL")
    cache.put(3, 3)
    print(f"  get(2)={cache.get(2)}  [PASS]" if cache.get(2) == -1 else "  FAIL")
