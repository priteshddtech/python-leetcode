"""
LeetCode #19 - Remove Nth Node From End of List
Difficulty: Medium
Category: Linked List
URL: https://leetcode.com/problems/remove-nth-node-from-end-of-list/

QUESTION:
    Remove the nth node from the end and return head.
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

def remove_nth_from_end_two_pointer(head: ListNode, n: int) -> ListNode:
    """
    Two pointers n apart

    Args:
        head: Head node of a linked list.
        n: Size or count parameter.

    Returns:
        Head node of the resulting linked list.
    """
    dummy = ListNode(0, head)  # Handle removing head
    first = second = dummy  # Gap of n+1
    for _ in range(n + 1):  # Move first ahead
        first = first.next
    while first:  # Move both until first hits end
        first = first.next
        second = second.next
    second.next = second.next.next  # Skip nth from end
    return dummy.next


# Best solution alias — used when this file is run directly
remove_nth_from_end = remove_nth_from_end_two_pointer

if __name__ == "__main__":
    print("Running BEST solution: remove_nth_from_end_two_pointer\n")
    head = _list_to_linked([1,2,3,4,5])
    result = _linked_to_list(remove_nth_from_end(head, 2))
    print(f"  after remove 2nd from end={result}  [{'PASS' if result == [1,2,3,5] else 'FAIL'}]")
