PROBLEMS = [
    {
        "category": "greedy",
        "category_label": "Greedy",
        "slug": "jump-game-problem",
        "number": 55,
        "title": "Jump Game",
        "difficulty": "Medium",
        "url_slug": "jump-game",
        "question": """Return true if you can reach last index starting at 0.""",
        "best": "can_jump_greedy",
        "alias": "can_jump",
        "solutions": [
            {"code": '''def can_jump_greedy(nums: list[int]) -> bool:
    """Solution 1: Track farthest reachable (BEST — O(n))."""
    goal = len(nums) - 1  # Target index
    for i in range(len(nums) - 1, -1, -1):  # Work backward
        if i + nums[i] >= goal:  # Can reach goal from i
            goal = i  # New goal to reach
    return goal == 0  # Can reach from start'''},
        ],
        "test_runner": '''print(f"  jump={can_jump([2,3,1,1,4])}  [PASS]" if can_jump([2,3,1,1,4]) else "  FAIL")''',
    },
    {
        "category": "greedy",
        "category_label": "Greedy",
        "slug": "jump-game-ii-problem",
        "number": 45,
        "title": "Jump Game II",
        "difficulty": "Medium",
        "url_slug": "jump-game-ii",
        "question": """Minimum jumps to reach last index.""",
        "best": "jump_greedy",
        "alias": "jump",
        "solutions": [
            {"code": '''def jump_greedy(nums: list[int]) -> int:
    """Solution 1: Greedy BFS layers (BEST)."""
    jumps = 0  # Jump count
    cur_end = 0  # End of current jump range
    farthest = 0  # Farthest reachable in current range
    for i in range(len(nums) - 1):  # Don't need jump from last
        farthest = max(farthest, i + nums[i])  # Extend reach
        if i == cur_end:  # Must jump to continue
            jumps += 1
            cur_end = farthest  # New range end
    return jumps'''},
        ],
        "test_runner": '''print(f"  jumps={jump([2,3,1,1,4])}  [PASS]" if jump([2,3,1,1,4])==2 else "  FAIL")''',
    },
    {
        "category": "greedy",
        "category_label": "Greedy",
        "slug": "gas-station-problem",
        "number": 134,
        "title": "Gas Station",
        "difficulty": "Medium",
        "url_slug": "gas-station",
        "question": """Return starting gas station index to complete circuit, or -1.""",
        "best": "can_complete_circuit_greedy",
        "alias": "can_complete_circuit",
        "solutions": [
            {"code": '''def can_complete_circuit_greedy(gas: list[int], cost: list[int]) -> int:
    """Solution 1: Single pass greedy (BEST)."""
    if sum(gas) < sum(cost):  # Impossible globally
        return -1
    tank = start = 0  # Current fuel and candidate start
    for i in range(len(gas)):
        tank += gas[i] - cost[i]  # Net at station i
        if tank < 0:  # Can't reach i+1 from start
            start = i + 1  # Try next start
            tank = 0  # Reset tank
    return start'''},
        ],
        "test_runner": '''print(f"  start={can_complete_circuit([1,2,3,4,5],[3,4,5,1,2])}  [PASS]" if can_complete_circuit([1,2,3,4,5],[3,4,5,1,2])==3 else "  FAIL")''',
    },
    {
        "category": "greedy",
        "category_label": "Greedy",
        "slug": "hand-of-straights-problem",
        "number": 846,
        "title": "Hand of Straights",
        "difficulty": "Medium",
        "url_slug": "hand-of-straights",
        "question": """Partition hand into groups of k consecutive cards.""",
        "best": "is_n_straight_hand",
        "alias": "is_n_straight_hand",
        "solutions": [
            {"code": '''def is_n_straight_hand(hand: list[int], groupSize: int) -> bool:
    """Solution 1: Sort + greedy count map (BEST)."""
    from collections import Counter
    if len(hand) % groupSize:  # Must divide evenly
        return False
    count = Counter(sorted(hand))  # Sorted unique cards with counts
    for card in count:  # Smallest remaining each round
        if count[card] > 0:
            need = count[card]  # Groups starting at card
            for i in range(groupSize):  # Consecutive run
                count[card + i] -= need
                if count[card + i] < 0:
                    return False
    return True'''},
        ],
        "test_runner": '''print(f"  straight={is_n_straight_hand([1,2,3,6,2,3,4,7,8],3)}  [PASS]" if is_n_straight_hand([1,2,3,6,2,3,4,7,8],3) else "  FAIL")''',
    },
    {
        "category": "greedy",
        "category_label": "Greedy",
        "slug": "partition-labels-problem",
        "number": 763,
        "title": "Partition Labels",
        "difficulty": "Medium",
        "url_slug": "partition-labels",
        "question": """Partition string into max parts where each letter appears in at most one part.""",
        "best": "partition_labels_greedy",
        "alias": "partition_labels",
        "solutions": [
            {"code": '''def partition_labels_greedy(s: str) -> list[int]:
    """Solution 1: Track last index per char (BEST)."""
    last = {c: i for i, c in enumerate(s)}  # Last occurrence
    end = 0  # Current partition must extend to end
    size = 0  # Current partition size
    result = []  # Partition sizes
    for i, c in enumerate(s):
        end = max(end, last[c])  # Extend boundary
        size += 1  # Count char in partition
        if i == end:  # Partition complete
            result.append(size)
            size = 0  # Reset for next
    return result'''},
        ],
        "test_runner": '''print(f"  parts={partition_labels('ababcbacadefegdehijhklij')}  [PASS]" if partition_labels('ababcbacadefegdehijhklij')==[9,7,8] else "  FAIL")''',
    },
    {
        "category": "greedy",
        "category_label": "Greedy",
        "slug": "merge-triplets-to-form-target-triplet-problem",
        "number": 1899,
        "title": "Merge Triplets to Form Target Triplet",
        "difficulty": "Medium",
        "url_slug": "merge-triplets-to-form-target-triplet",
        "question": """Can we pick triplets (max per position) to equal target?""",
        "best": "merge_triplets_greedy",
        "alias": "merge_triplets",
        "solutions": [
            {"code": '''def merge_triplets_greedy(triplets: list[list[int]], target: list[int]) -> bool:
    """Solution 1: Collect good triplets greedily (BEST)."""
    good = [False, False, False]  # Each target coord satisfied
    for a, b, c in triplets:  # Each triplet
        if a > target[0] or b > target[1] or c > target[2]:  # Exceeds target
            continue
        if a == target[0]:
            good[0] = True
        if b == target[1]:
            good[1] = True
        if c == target[2]:
            good[2] = True
    return all(good)  # All coordinates matched'''},
        ],
        "test_runner": '''print(f"  merge={merge_triplets([[2,5,3],[1,8,4],[1,7,5]],[2,7,5])}  [PASS]" if merge_triplets([[2,5,3],[1,8,4],[1,7,5]],[2,7,5]) else "  FAIL")''',
    },
]
