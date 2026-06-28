"""
LeetCode #206 - Reverse Linked List
Difficulty: Easy
Category: Linked List
URL: https://leetcode.com/problems/reverse-linked-list/

QUESTION:
    Reverse a singly linked list and return the new head.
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

class ListNode:
    """
    Singly linked list node used by linked-list problems.
    """
    def __init__(self, val=0, next=None):
        """
        Initialize a new `ListNode` instance.

        Args:
            val: Integer value to insert, store, or compare.
            next: Next.

        Returns:
            None.
        """
        self.val = val
        self.next = next


def reverse_list_recursive(head: ListNode) -> ListNode:
    """
    Recursive reverse

    Args:
        head: Head node of a linked list.

    Returns:
        Head node of the resulting linked list.
    """
    if not head or not head.next:  # Empty or single node
        return head
    new_head = reverse_list_recursive(head.next)  # Reverse rest
    head.next.next = head  # Point next back to head
    head.next = None  # Break old forward link
    return new_head

def reverse_list_iterative(head: ListNode) -> ListNode:
    """
    Iterative three-pointer

    Complexity: O(n), O(1)

    Args:
        head: Head node of a linked list.

    Returns:
        Head node of the resulting linked list.
    """
    prev = None  # Reversed portion head
    while head:  # Walk original list
        nxt = head.next  # Save next node
        head.next = prev  # Reverse link
        prev = head  # Advance prev
        head = nxt  # Advance head
    return prev  # New head


# Best solution alias — used when this file is run directly
reverse_list = reverse_list_iterative

if __name__ == "__main__":
    print("Running BEST solution: reverse_list_iterative\n")
    head = _list_to_linked([1,2,3,4,5])
    result = _linked_to_list(reverse_list(head))
    print(f"  reversed={result}  [{'PASS' if result == [5,4,3,2,1] else 'FAIL'}]")
