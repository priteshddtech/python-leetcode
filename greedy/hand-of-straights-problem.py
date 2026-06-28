"""
LeetCode #846 - Hand of Straights
Difficulty: Medium
Category: Greedy
URL: https://leetcode.com/problems/hand-of-straights/

QUESTION:
    Partition hand into groups of k consecutive cards.
"""

def is_n_straight_hand(hand: list[int], groupSize: int) -> bool:
    """
    Sort + greedy count map

    Args:
        hand: List of card values.
        groupSize: Required group size.

    Returns:
        True if the condition holds; otherwise False.
    """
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
    return True


# Best solution alias — used when this file is run directly
is_n_straight_hand = is_n_straight_hand

if __name__ == "__main__":
    print("Running BEST solution: is_n_straight_hand\n")
    print(f"  straight={is_n_straight_hand([1,2,3,6,2,3,4,7,8],3)}  [PASS]" if is_n_straight_hand([1,2,3,6,2,3,4,7,8],3) else "  FAIL")
