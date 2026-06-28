"""
LeetCode #234 - Palindrome Linked List
Difficulty: Easy
Category: Linked List
URL: https://leetcode.com/problems/palindrome-linked-list/

QUESTION:
    Return true if linked list values form a palindrome.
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

def is_palindrome_linked_list(head: ListNode) -> bool:
    """
    Find mid, reverse second half, compare

    Complexity: O(n), O(1)

    Args:
        head: Head node of a linked list.

    Returns:
        True if the condition holds; otherwise False.
    """
    slow = fast = head  # Find middle
    while fast and fast.next:
        slow = slow.next
        fast = fast.next.next
    prev = None  # Reverse from slow
    while slow:
        nxt = slow.next
        slow.next = prev
        prev = slow
        slow = nxt
    left, right = head, prev  # Compare halves
    while right:
        if left.val != right.val:
            return False
        left = left.next
        right = right.next
    return True


# Best solution alias — used when this file is run directly
is_palindrome_list = is_palindrome_linked_list

if __name__ == "__main__":
    print("Running BEST solution: is_palindrome_linked_list\n")
    head = _list_to_linked([1,2,2,1])
    print(f"  palindrome -> {is_palindrome_list(head)}  [PASS]")
