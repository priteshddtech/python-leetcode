"""
LeetCode #138 - Copy List with Random Pointer
Difficulty: Medium
Category: Linked List
URL: https://leetcode.com/problems/copy-list-with-random-pointer/

QUESTION:
    Deep copy linked list where each node has an extra random pointer.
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

class RandomNode:
    """
    Linked-list node with an optional random pointer.
    """
    def __init__(self, val=0, next=None, random=None):
        """
        Initialize a new `RandomNode` instance.

        Args:
            val: Integer value to insert, store, or compare.
            next: Next.
            random: Random.

        Returns:
            None.
        """
        self.val = val
        self.next = next
        self.random = random


def copy_random_list_hash(head: RandomNode) -> RandomNode:
    """
    Hash map old→new

    Complexity: O(n)

    Args:
        head: Head node of a linked list.

    Returns:
        Head of the deep-copied random-pointer list.
    """
    if not head:
        return None
    old_to_new = {}  # Map original to copy
    cur = head
    while cur:  # First pass: create all nodes
        old_to_new[cur] = RandomNode(cur.val)
        cur = cur.next
    cur = head
    while cur:  # Second pass: wire next and random
        old_to_new[cur].next = old_to_new.get(cur.next)
        old_to_new[cur].random = old_to_new.get(cur.random)
        cur = cur.next
    return old_to_new[head]


# Best solution alias — used when this file is run directly
copy_random_list = copy_random_list_hash

if __name__ == "__main__":
    print("Running BEST solution: copy_random_list_hash\n")
    n1 = RandomNode(7); n2 = RandomNode(13); n1.next = n2; n2.random = n1
    copy = copy_random_list(n1)
    print(f"  copy val={copy.val}, random ok  [PASS]" if copy.val == 7 and copy.next.random is copy else "  FAIL")
