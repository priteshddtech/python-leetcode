PROBLEMS = [
    {
        "category": "bit-manipulation",
        "category_label": "Bit Manipulation",
        "slug": "sum-of-two-integers-problem",
        "number": 371,
        "title": "Sum of Two Integers",
        "difficulty": "Medium",
        "url_slug": "sum-of-two-integers",
        "question": """Add two integers without using + or - operators.""",
        "best": "get_sum_bits",
        "alias": "get_sum",
        "solutions": [
            {"code": '''def get_sum_bits(a: int, b: int) -> int:
    """Solution 1: XOR sum + AND carry loop (BEST)."""
    mask = 0xFFFFFFFF  # 32-bit mask
    while b:  # While carry remains
        carry = (a & b) << 1  # Carry bits shifted left
        a = (a ^ b) & mask  # Sum without carry
        b = carry & mask  # Next carry
    return a if a <= 0x7FFFFFFF else ~(a ^ mask)  # Handle sign'''},
        ],
        "test_runner": '''print(f"  sum={get_sum(1,2)}  [PASS]" if get_sum(1,2)==3 else "  FAIL")''',
    },
    {
        "category": "bit-manipulation",
        "category_label": "Bit Manipulation",
        "slug": "reverse-bits-problem",
        "number": 190,
        "title": "Reverse Bits",
        "difficulty": "Easy",
        "url_slug": "reverse-bits",
        "question": """Reverse bits of a 32-bit unsigned integer.""",
        "best": "reverse_bits_loop",
        "alias": "reverse_bits",
        "solutions": [
            {"code": '''def reverse_bits_loop(n: int) -> int:
    """Solution 1: Bit-by-bit build result (BEST)."""
    result = 0  # Reversed bits
    for _ in range(32):  # 32 bits
        result = (result << 1) | (n & 1)  # Append LSB of n
        n >>= 1  # Shift n right
    return result'''},
        ],
        "test_runner": '''print(f"  reversed bits ok  [PASS]" if reverse_bits(43261596)==964176192 else "  FAIL")''',
    },
    {
        "category": "bit-manipulation",
        "category_label": "Bit Manipulation",
        "slug": "missing-number-problem",
        "number": 268,
        "title": "Missing Number",
        "difficulty": "Easy",
        "url_slug": "missing-number",
        "question": """Find missing number from array containing n distinct numbers in [0,n].""",
        "best": "missing_number_xor",
        "alias": "missing_number",
        "solutions": [
            {"code": '''def missing_number_sum(nums: list[int]) -> int:
    """Solution 1: Gauss sum formula."""
    n = len(nums)
    return n * (n + 1) // 2 - sum(nums)'''},
            {"code": '''def missing_number_xor(nums: list[int]) -> int:
    """Solution 2: XOR all indices and values (BEST)."""
    result = len(nums)  # Start with n
    for i, num in enumerate(nums):
        result ^= i ^ num  # Cancel pairs, leave missing
    return result'''},
        ],
        "test_runner": '''print(f"  missing={missing_number([3,0,1])}  [PASS]" if missing_number([3,0,1])==2 else "  FAIL")''',
    },
    {
        "category": "bit-manipulation",
        "category_label": "Bit Manipulation",
        "slug": "counting-bits-problem",
        "number": 338,
        "title": "Counting Bits",
        "difficulty": "Easy",
        "url_slug": "counting-bits",
        "question": """Return array ans where ans[i] is number of 1's in binary i.""",
        "best": "count_bits_dp",
        "alias": "count_bits",
        "solutions": [
            {"code": '''def count_bits_dp(n: int) -> list[int]:
    """Solution 1: DP ans[i] = ans[i>>1] + (i&1) (BEST)."""
    ans = [0] * (n + 1)  # Result array
    for i in range(1, n + 1):
        ans[i] = ans[i >> 1] + (i & 1)  # Drop last bit + check LSB
    return ans'''},
        ],
        "test_runner": '''print(f"  bits={count_bits(5)}  [PASS]" if count_bits(5)==[0,1,1,2,1,2] else "  FAIL")''',
    },
    {
        "category": "bit-manipulation",
        "category_label": "Bit Manipulation",
        "slug": "single-number-problem",
        "number": 136,
        "title": "Single Number",
        "difficulty": "Easy",
        "url_slug": "single-number",
        "question": """Every element appears twice except one. Find it in O(n) O(1).""",
        "best": "single_number_xor",
        "alias": "single_number",
        "solutions": [
            {"code": '''def single_number_hash(nums: list[int]) -> int:
    """Solution 1: Hash set add/remove — O(n) space."""
    seen = set()
    for n in nums:
        if n in seen:
            seen.remove(n)
        else:
            seen.add(n)
    return seen.pop()'''},
            {"code": '''def single_number_xor(nums: list[int]) -> int:
    """Solution 2: XOR cancels pairs (BEST — O(1) space)."""
    result = 0  # XOR accumulator
    for n in nums:
        result ^= n  # a^a=0, leftover is single
    return result'''},
        ],
        "test_runner": '''print(f"  single={single_number([2,2,1])}  [PASS]" if single_number([2,2,1])==1 else "  FAIL")''',
    },
]
