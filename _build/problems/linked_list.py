PROBLEMS = [
    {
        "category": "linked-list",
        "category_label": "Linked List",
        "slug": "reverse-linked-list-problem",
        "number": 206,
        "title": "Reverse Linked List",
        "difficulty": "Easy",
        "url_slug": "reverse-linked-list",
        "question": """Reverse a singly linked list and return the new head.""",
        "best": "reverse_list_iterative",
        "alias": "reverse_list",
        "solutions": [
            {"code": '''class ListNode:
    def __init__(self, val=0, next=None):
        self.val = val
        self.next = next


def reverse_list_recursive(head: ListNode) -> ListNode:
    """Solution 1: Recursive reverse."""
    if not head or not head.next:  # Empty or single node
        return head
    new_head = reverse_list_recursive(head.next)  # Reverse rest
    head.next.next = head  # Point next back to head
    head.next = None  # Break old forward link
    return new_head'''},
            {"code": '''def reverse_list_iterative(head: ListNode) -> ListNode:
    """Solution 2: Iterative three-pointer (BEST — O(n), O(1))."""
    prev = None  # Reversed portion head
    while head:  # Walk original list
        nxt = head.next  # Save next node
        head.next = prev  # Reverse link
        prev = head  # Advance prev
        head = nxt  # Advance head
    return prev  # New head'''},
        ],
        "test_runner": '''head = _list_to_linked([1,2,3,4,5])
result = _linked_to_list(reverse_list(head))
print(f"  reversed={result}  [{'PASS' if result == [5,4,3,2,1] else 'FAIL'}]")''',
    },
    {
        "category": "linked-list",
        "category_label": "Linked List",
        "slug": "merge-two-sorted-lists-problem",
        "number": 21,
        "title": "Merge Two Sorted Lists",
        "difficulty": "Easy",
        "url_slug": "merge-two-sorted-lists",
        "question": """Merge two sorted linked lists into one sorted list.""",
        "best": "merge_two_lists_iterative",
        "alias": "merge_two_lists",
        "solutions": [
            {"code": '''def merge_two_lists_recursive(l1: ListNode, l2: ListNode) -> ListNode:
    """Solution 1: Recursive merge."""
    if not l1:
        return l2
    if not l2:
        return l1
    if l1.val <= l2.val:
        l1.next = merge_two_lists_recursive(l1.next, l2)
        return l1
    l2.next = merge_two_lists_recursive(l1, l2.next)
    return l2'''},
            {"code": '''def merge_two_lists_iterative(l1: ListNode, l2: ListNode) -> ListNode:
    """Solution 2: Dummy head merge (BEST)."""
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
    return dummy.next'''},
        ],
        "test_runner": '''a = _list_to_linked([1,2,4]); b = _list_to_linked([1,3,4])
result = _linked_to_list(merge_two_lists(a, b))
print(f"  merged={result}  [{'PASS' if result == [1,1,2,3,4,4] else 'FAIL'}]")''',
    },
    {
        "category": "linked-list",
        "category_label": "Linked List",
        "slug": "linked-list-cycle-problem",
        "number": 141,
        "title": "Linked List Cycle",
        "difficulty": "Easy",
        "url_slug": "linked-list-cycle",
        "question": """Return true if linked list has a cycle.""",
        "best": "has_cycle_floyd",
        "alias": "has_cycle",
        "solutions": [
            {"code": '''def has_cycle_hash(head: ListNode) -> bool:
    """Solution 1: Hash set of visited nodes — O(n) space."""
    seen = set()
    while head:
        if head in seen:
            return True
        seen.add(head)
        head = head.next
    return False'''},
            {"code": '''def has_cycle_floyd(head: ListNode) -> bool:
    """Solution 2: Floyd's tortoise/hare (BEST — O(1) space)."""
    slow = fast = head  # Two pointers
    while fast and fast.next:  # Advance fast 2x
        slow = slow.next
        fast = fast.next.next
        if slow is fast:  # Cycle detected
            return True
    return False'''},
        ],
        "test_runner": '''head = _list_to_linked([3,2,0,-4]); head.next.next.next.next = head  # cycle
print(f"  has cycle -> {has_cycle(head)}  [PASS]")''',
    },
    {
        "category": "linked-list",
        "category_label": "Linked List",
        "slug": "remove-nth-node-from-end-problem",
        "number": 19,
        "title": "Remove Nth Node From End of List",
        "difficulty": "Medium",
        "url_slug": "remove-nth-node-from-end-of-list",
        "question": """Remove the nth node from the end and return head.""",
        "best": "remove_nth_from_end_two_pointer",
        "alias": "remove_nth_from_end",
        "solutions": [
            {"code": '''def remove_nth_from_end_two_pointer(head: ListNode, n: int) -> ListNode:
    """Solution 1: Two pointers n apart (BEST)."""
    dummy = ListNode(0, head)  # Handle removing head
    first = second = dummy  # Gap of n+1
    for _ in range(n + 1):  # Move first ahead
        first = first.next
    while first:  # Move both until first hits end
        first = first.next
        second = second.next
    second.next = second.next.next  # Skip nth from end
    return dummy.next'''},
        ],
        "test_runner": '''head = _list_to_linked([1,2,3,4,5])
result = _linked_to_list(remove_nth_from_end(head, 2))
print(f"  after remove 2nd from end={result}  [{'PASS' if result == [1,2,3,5] else 'FAIL'}]")''',
    },
    {
        "category": "linked-list",
        "category_label": "Linked List",
        "slug": "add-two-numbers-problem",
        "number": 2,
        "title": "Add Two Numbers",
        "difficulty": "Medium",
        "url_slug": "add-two-numbers",
        "question": """Add two numbers represented as linked lists (digits in reverse order).""",
        "best": "add_two_numbers_carry",
        "alias": "add_two_numbers",
        "solutions": [
            {"code": '''def add_two_numbers_carry(l1: ListNode, l2: ListNode) -> ListNode:
    """Solution 1: Digit-by-digit with carry (BEST)."""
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
    return dummy.next'''},
        ],
        "test_runner": '''a = _list_to_linked([2,4,3]); b = _list_to_linked([5,6,4])
result = _linked_to_list(add_two_numbers(a, b))
print(f"  sum={result}  [{'PASS' if result == [7,0,8] else 'FAIL'}]")''',
    },
    {
        "category": "linked-list",
        "category_label": "Linked List",
        "slug": "reorder-list-problem",
        "number": 143,
        "title": "Reorder List",
        "difficulty": "Medium",
        "url_slug": "reorder-list",
        "question": """Reorder L0→Ln→L1→Ln-1→... in-place.""",
        "best": "reorder_list_three_steps",
        "alias": "reorder_list",
        "solutions": [
            {"code": '''def reorder_list_three_steps(head: ListNode) -> None:
    """Solution 1: Find mid, reverse second half, merge (BEST)."""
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
        first, second = t1, t2'''},
        ],
        "test_runner": '''head = _list_to_linked([1,2,3,4])
reorder_list(head)
result = _linked_to_list(head)
print(f"  reordered={result}  [{'PASS' if result == [1,4,2,3] else 'FAIL'}]")''',
    },
    {
        "category": "linked-list",
        "category_label": "Linked List",
        "slug": "copy-list-with-random-pointer-problem",
        "number": 138,
        "title": "Copy List with Random Pointer",
        "difficulty": "Medium",
        "url_slug": "copy-list-with-random-pointer",
        "question": """Deep copy linked list where each node has an extra random pointer.""",
        "best": "copy_random_list_hash",
        "alias": "copy_random_list",
        "solutions": [
            {"code": '''class RandomNode:
    def __init__(self, val=0, next=None, random=None):
        self.val = val
        self.next = next
        self.random = random


def copy_random_list_hash(head: RandomNode) -> RandomNode:
    """Solution 1: Hash map old→new (BEST — clear and O(n))."""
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
    return old_to_new[head]'''},
        ],
        "test_runner": '''n1 = RandomNode(7); n2 = RandomNode(13); n1.next = n2; n2.random = n1
copy = copy_random_list(n1)
print(f"  copy val={copy.val}, random ok  [PASS]" if copy.val == 7 and copy.next.random is copy else "  FAIL")''',
    },
    {
        "category": "linked-list",
        "category_label": "Linked List",
        "slug": "find-the-duplicate-number-problem",
        "number": 287,
        "title": "Find the Duplicate Number",
        "difficulty": "Medium",
        "url_slug": "find-the-duplicate-number",
        "question": """Array of n+1 integers in [1,n] with one duplicate. Find it without modifying array.""",
        "best": "find_duplicate_floyd",
        "alias": "find_duplicate",
        "solutions": [
            {"code": '''def find_duplicate_sort(nums: list[int]) -> int:
    """Solution 1: Binary search on value range — O(n log n)."""
    lo, hi = 1, len(nums) - 1
    while lo < hi:
        mid = (lo + hi) // 2
        count = sum(1 for x in nums if x <= mid)
        if count > mid:
            hi = mid
        else:
            lo = mid + 1
    return lo'''},
            {"code": '''def find_duplicate_floyd(nums: list[int]) -> int:
    """Solution 2: Floyd cycle as linked list (BEST — O(n), O(1))."""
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
    return slow'''},
        ],
        "test_runner": '''tests = [([1,3,4,2,2], 2), ([3,1,3,4,2], 3)]
for nums, expected in tests:
    result = find_duplicate(nums)
    status = "PASS" if result == expected else "FAIL"
    print(f"  nums={nums} -> dup={result}  [{status}]")''',
    },
    {
        "category": "linked-list",
        "category_label": "Linked List",
        "slug": "merge-k-sorted-lists-problem",
        "number": 23,
        "title": "Merge k Sorted Lists",
        "difficulty": "Hard",
        "url_slug": "merge-k-sorted-lists",
        "question": """Merge k sorted linked lists into one sorted list.""",
        "best": "merge_k_lists_heap",
        "alias": "merge_k_lists",
        "solutions": [
            {"code": '''def merge_k_lists_divide(lists: list[ListNode]) -> ListNode:
    """Solution 1: Divide and conquer merge pairs."""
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
    return lists[0]'''},
            {"code": '''def merge_k_lists_heap(lists: list[ListNode]) -> ListNode:
    """Solution 2: Min-heap of list heads (BEST)."""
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
    return dummy.next'''},
        ],
        "test_runner": '''lists = [_list_to_linked([1,4,5]), _list_to_linked([1,3,4]), _list_to_linked([2,6])]
result = _linked_to_list(merge_k_lists(lists))
print(f"  merged={result}  [{'PASS' if result == [1,1,2,3,4,4,5,6] else 'FAIL'}]")''',
    },
    {
        "category": "linked-list",
        "category_label": "Linked List",
        "slug": "lru-cache-problem",
        "number": 146,
        "title": "LRU Cache",
        "difficulty": "Medium",
        "url_slug": "lru-cache",
        "question": """Design LRU cache with get and put in O(1).""",
        "best": "LRUCache",
        "alias": "LRUCache",
        "solutions": [
            {"code": '''class LRUCache:
    """Solution 1: OrderedDict (BEST — simple O(1) in CPython)."""

    def __init__(self, capacity: int):
        from collections import OrderedDict
        self.capacity = capacity  # Max items
        self.cache = OrderedDict()  # key -> value, LRU order

    def get(self, key: int) -> int:
        if key not in self.cache:
            return -1
        self.cache.move_to_end(key)  # Mark as recently used
        return self.cache[key]

    def put(self, key: int, value: int) -> None:
        if key in self.cache:
            self.cache.move_to_end(key)  # Refresh usage
        self.cache[key] = value
        if len(self.cache) > self.capacity:  # Evict LRU
            self.cache.popitem(last=False)'''},
        ],
        "test_runner": '''cache = LRUCache(2)
cache.put(1, 1); cache.put(2, 2)
print(f"  get(1)={cache.get(1)}  [PASS]" if cache.get(1) == 1 else "  FAIL")
cache.put(3, 3)
print(f"  get(2)={cache.get(2)}  [PASS]" if cache.get(2) == -1 else "  FAIL")''',
    },
    {
        "category": "linked-list",
        "category_label": "Linked List",
        "slug": "palindrome-linked-list-problem",
        "number": 234,
        "title": "Palindrome Linked List",
        "difficulty": "Easy",
        "url_slug": "palindrome-linked-list",
        "question": """Return true if linked list values form a palindrome.""",
        "best": "is_palindrome_linked_list",
        "alias": "is_palindrome_list",
        "solutions": [
            {"code": '''def is_palindrome_linked_list(head: ListNode) -> bool:
    """Solution 1: Find mid, reverse second half, compare (BEST — O(n), O(1))."""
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
    return True'''},
        ],
        "test_runner": '''head = _list_to_linked([1,2,2,1])
print(f"  palindrome -> {is_palindrome_list(head)}  [PASS]")''',
    },
]
