"""
LeetCode #23 - Merge k Sorted Lists
Difficulty: Hard
Category: Linked List
URL: https://leetcode.com/problems/merge-k-sorted-lists/

QUESTION:
    Merge k sorted linked lists into one sorted list.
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

def merge_k_lists_divide(lists: list[ListNode]) -> ListNode:
    """
    Divide and conquer merge pairs

    Args:
        lists: List of linked list heads.

    Returns:
        Head node of the resulting linked list.
    """
    if not lists:
        return None

    def merge_two(a, b):
        dummy = ListNode(0)
        cur = dummy
        while a and b:
            if a.val <= b.val:
                cur.next, a = a, a.next
            else:
                cur.next, b = b, b.next
            cur = cur.next
        cur.next = a or b
        return dummy.next

    while len(lists) > 1:  # Pairwise merge
        merged = []
        for i in range(0, len(lists), 2):
            l1 = lists[i]
            l2 = lists[i + 1] if i + 1 < len(lists) else None
            merged.append(merge_two(l1, l2))
        lists = merged
    return lists[0]

def merge_k_lists_heap(lists: list[ListNode]) -> ListNode:
    """
    Min-heap of list heads

    Args:
        lists: List of linked list heads.

    Returns:
        Head node of the resulting linked list.
    """
    import heapq
    heap = []  # (value, index, node)
    for i, node in enumerate(lists):
        if node:
            heapq.heappush(heap, (node.val, i, node))
    dummy = ListNode(0)
    cur = dummy
    while heap:
        val, i, node = heapq.heappop(heap)
        cur.next = node
        cur = cur.next
        if node.next:
            heapq.heappush(heap, (node.next.val, i, node.next))
    return dummy.next


# Best solution alias — used when this file is run directly
merge_k_lists = merge_k_lists_heap

if __name__ == "__main__":
    print("Running BEST solution: merge_k_lists_heap\n")
    lists = [_list_to_linked([1,4,5]), _list_to_linked([1,3,4]), _list_to_linked([2,6])]
    result = _linked_to_list(merge_k_lists(lists))
    print(f"  merged={result}  [{'PASS' if result == [1,1,2,3,4,4,5,6] else 'FAIL'}]")
