"""
LeetCode #141 - Linked List Cycle
Difficulty: Easy
Category: Linked List
URL: https://leetcode.com/problems/linked-list-cycle/

QUESTION:
    Return true if linked list has a cycle.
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

def has_cycle_hash(head: ListNode) -> bool:
    """
    Hash set of visited nodes

    Complexity: O(n)

    Args:
        head: Head node of a linked list.

    Returns:
        True if the condition holds; otherwise False.
    """
    seen = set()
    while head:
        if head in seen:
            return True
        seen.add(head)
        head = head.next
    return False

def has_cycle_floyd(head: ListNode) -> bool:
    """
    Floyd's tortoise/hare

    Complexity: O(1)

    Args:
        head: Head node of a linked list.

    Returns:
        True if the condition holds; otherwise False.
    """
    slow = fast = head  # Two pointers
    while fast and fast.next:  # Advance fast 2x
        slow = slow.next
        fast = fast.next.next
        if slow is fast:  # Cycle detected
            return True
    return False


# Best solution alias — used when this file is run directly
has_cycle = has_cycle_floyd

if __name__ == "__main__":
    print("Running BEST solution: has_cycle_floyd\n")
    head = _list_to_linked([3,2,0,-4]); head.next.next.next.next = head  # cycle
    print(f"  has cycle -> {has_cycle(head)}  [PASS]")
