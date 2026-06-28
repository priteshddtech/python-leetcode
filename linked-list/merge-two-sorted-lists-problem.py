"""
LeetCode #21 - Merge Two Sorted Lists
Difficulty: Easy
Category: Linked List
URL: https://leetcode.com/problems/merge-two-sorted-lists/

QUESTION:
    Merge two sorted linked lists into one sorted list.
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

def merge_two_lists_recursive(l1: ListNode, l2: ListNode) -> ListNode:
    """
    Recursive merge

    Args:
        l1: First linked list head node.
        l2: Second linked list head node.

    Returns:
        Head node of the resulting linked list.
    """
    if not l1:
        return l2
    if not l2:
        return l1
    if l1.val <= l2.val:
        l1.next = merge_two_lists_recursive(l1.next, l2)
        return l1
    l2.next = merge_two_lists_recursive(l1, l2.next)
    return l2

def merge_two_lists_iterative(l1: ListNode, l2: ListNode) -> ListNode:
    """
    Dummy head merge

    Args:
        l1: First linked list head node.
        l2: Second linked list head node.

    Returns:
        Head node of the resulting linked list.
    """
    dummy = ListNode(0)  # Result builder
    cur = dummy  # Tail pointer
    while l1 and l2:  # While both have nodes
        if l1.val <= l2.val:  # Take smaller head
            cur.next = l1
            l1 = l1.next
        else:
            cur.next = l2
            l2 = l2.next
        cur = cur.next  # Advance tail
    cur.next = l1 or l2  # Attach remainder
    return dummy.next


# Best solution alias — used when this file is run directly
merge_two_lists = merge_two_lists_iterative

if __name__ == "__main__":
    print("Running BEST solution: merge_two_lists_iterative\n")
    a = _list_to_linked([1,2,4]); b = _list_to_linked([1,3,4])
    result = _linked_to_list(merge_two_lists(a, b))
    print(f"  merged={result}  [{'PASS' if result == [1,1,2,3,4,4] else 'FAIL'}]")
