"""
LeetCode #143 - Reorder List
Difficulty: Medium
Category: Linked List
URL: https://leetcode.com/problems/reorder-list/

QUESTION:
    Reorder L0→Ln→L1→Ln-1→... in-place.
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

def reorder_list_three_steps(head: ListNode) -> None:
    """
    Find mid, reverse second half, merge

    Args:
        head: Head node of a linked list.
    """
    if not head or not head.next:
        return
    slow, fast = head, head.next  # Find mid (second starts at slow.next)
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    second = slow.next  # Second half head
    slow.next = None  # Split list
    prev = None  # Reverse second half
    while second:
        nxt = second.next
        second.next = prev
        prev = second
        second = nxt
    first, second = head, prev  # Merge alternating
    while second:
        t1, t2 = first.next, second.next
        first.next = second
        second.next = t1
        first, second = t1, t2


# Best solution alias — used when this file is run directly
reorder_list = reorder_list_three_steps

if __name__ == "__main__":
    print("Running BEST solution: reorder_list_three_steps\n")
    head = _list_to_linked([1,2,3,4])
    reorder_list(head)
    result = _linked_to_list(head)
    print(f"  reordered={result}  [{'PASS' if result == [1,4,2,3] else 'FAIL'}]")
