"""
LeetCode #134 - Gas Station
Difficulty: Medium
Category: Greedy
URL: https://leetcode.com/problems/gas-station/

QUESTION:
    Return starting gas station index to complete circuit, or -1.
"""

def can_complete_circuit_greedy(gas: list[int], cost: list[int]) -> int:
    """
    Single pass greedy

    Args:
        gas: Gas available at each station.
        cost: Travel cost between stations.

    Returns:
        Integer result for the problem.
    """
    if sum(gas) < sum(cost):  # Impossible globally
        return -1
    tank = start = 0  # Current fuel and candidate start
    for i in range(len(gas)):
        tank += gas[i] - cost[i]  # Net at station i
        if tank < 0:  # Can't reach i+1 from start
            start = i + 1  # Try next start
            tank = 0  # Reset tank
    return start


# Best solution alias — used when this file is run directly
can_complete_circuit = can_complete_circuit_greedy

if __name__ == "__main__":
    print("Running BEST solution: can_complete_circuit_greedy\n")
    print(f"  start={can_complete_circuit([1,2,3,4,5],[3,4,5,1,2])}  [PASS]" if can_complete_circuit([1,2,3,4,5],[3,4,5,1,2])==3 else "  FAIL")
