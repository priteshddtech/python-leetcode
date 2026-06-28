"""
LeetCode #621 - Task Scheduler
Difficulty: Medium
Category: Heap / Priority Queue
URL: https://leetcode.com/problems/task-scheduler/

QUESTION:
    Minimum intervals to finish tasks with cooldown n between same tasks.
"""

def least_intervals_formula(tasks: list[str], n: int) -> int:
    """
    Math formula from max frequency

    Args:
        tasks: List of task identifiers.
        n: Size or count parameter.

    Returns:
        Integer result for the problem.
    """
    from collections import Counter
    count = Counter(tasks)  # Task frequencies
    max_freq = max(count.values())  # Highest frequency
    max_count = sum(1 for f in count.values() if f == max_freq)  # Tasks with max freq
    part_count = max_freq - 1  # Gaps between max-freq blocks
    part_length = n + 1  # Slots per gap including cooldown
    empty_slots = part_count * part_length  # Minimum slots needed
    available = len(tasks) - max_count  # Tasks filling empty slots
    idle = max(0, empty_slots - available)  # Extra idle time
    return len(tasks) + idle


# Best solution alias — used when this file is run directly
least_intervals = least_intervals_formula

if __name__ == "__main__":
    print("Running BEST solution: least_intervals_formula\n")
    print(f"  intervals={least_intervals(['A','A','A','B','B','B'],2)}  [PASS]" if least_intervals(['A','A','A','B','B','B'],2)==8 else "  FAIL")
