"""
LeetCode #2 - Add Two Numbers
Difficulty: Medium
Category: Linked List
URL: https://leetcode.com/problems/add-two-numbers/

QUESTION:
    Add two numbers represented as linked lists (digits in reverse order).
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

def add_two_numbers_carry(l1: ListNode, l2: ListNode) -> ListNode:
    """
    Digit-by-digit with carry

    Args:
        l1: First linked list head node.
        l2: Second linked list head node.

    Returns:
        Head node of the resulting linked list.
    """
    dummy = ListNode(0)  # Result list
    cur = dummy  # Tail
    carry = 0  # Running carry
    while l1 or l2 or carry:  # While digits or carry remain
        total = carry  # Start with carry
        if l1:
            total += l1.val
            l1 = l1.next
        if l2:
            total += l2.val
            l2 = l2.next
        carry, digit = divmod(total, 10)  # Split carry and digit
        cur.next = ListNode(digit)  # Append digit node
        cur = cur.next
    return dummy.next


# Best solution alias — used when this file is run directly
add_two_numbers = add_two_numbers_carry

if __name__ == "__main__":
    print("Running BEST solution: add_two_numbers_carry\n")
    a = _list_to_linked([2,4,3]); b = _list_to_linked([5,6,4])
    result = _linked_to_list(add_two_numbers(a, b))
    print(f"  sum={result}  [{'PASS' if result == [7,0,8] else 'FAIL'}]")
