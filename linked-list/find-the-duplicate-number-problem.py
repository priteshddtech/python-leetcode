"""
LeetCode #287 - Find the Duplicate Number
Difficulty: Medium
Category: Linked List
URL: https://leetcode.com/problems/find-the-duplicate-number/

QUESTION:
    Array of n+1 integers in [1,n] with one duplicate. Find it without modifying array.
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

def find_duplicate_sort(nums: list[int]) -> int:
    """
    Binary search on value range

    Complexity: O(n log n)

    Args:
        nums: Input list of integers.

    Returns:
        Integer result for the problem.
    """
    lo, hi = 1, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        count = sum(1 for x in nums if x <= mid)
        if count > mid:
            hi = mid
        else:
            lo = mid + 1
    return lo

def find_duplicate_floyd(nums: list[int]) -> int:
    """
    Floyd cycle as linked list

    Complexity: O(n), O(1)

    Args:
        nums: Input list of integers.

    Returns:
        Integer result for the problem.
    """
    slow = fast = nums[0]  # Treat index as next pointer
    while True:  # Find intersection
        slow = nums[slow]
        fast = nums[nums[fast]]
        if slow == fast:
            break
    slow = nums[0]  # Find cycle entrance = duplicate
    while slow != fast:
        slow = nums[slow]
        fast = nums[fast]
    return slow


# Best solution alias — used when this file is run directly
find_duplicate = find_duplicate_floyd

if __name__ == "__main__":
    print("Running BEST solution: find_duplicate_floyd\n")
    tests = [([1,3,4,2,2], 2), ([3,1,3,4,2], 3)]
    for nums, expected in tests:
        result = find_duplicate(nums)
        status = "PASS" if result == expected else "FAIL"
        print(f"  nums={nums} -> dup={result}  [{status}]")
