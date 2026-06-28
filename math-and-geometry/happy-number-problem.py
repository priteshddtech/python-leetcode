"""
LeetCode #202 - Happy Number
Difficulty: Easy
Category: Math & Geometry
URL: https://leetcode.com/problems/happy-number/

QUESTION:
    Replace n by sum of squares of digits until 1 (happy) or loop.
"""

def is_happy_floyd(n: int) -> bool:
    """
    Floyd cycle detection on digit-square sum

    Args:
        n: Size or count parameter.

    Returns:
        True if the condition holds; otherwise False.
    """
    def next_num(x):
        return sum(int(d) ** 2 for d in str(x))  # Sum of squared digits

    slow = fast = n  # Cycle detection
    while True:
        slow = next_num(slow)
        fast = next_num(next_num(fast))
        if slow == 1:  # Reached happy number
            return True
        if slow == fast:  # Cycle without reaching 1
            return False


# Best solution alias — used when this file is run directly
is_happy = is_happy_floyd

if __name__ == "__main__":
    print("Running BEST solution: is_happy_floyd\n")
    print(f"  happy 19={is_happy(19)}  [PASS]" if is_happy(19) else "  FAIL")
    print(f"  unhappy 2={not is_happy(2)}  [PASS]" if not is_happy(2) else "  FAIL")
