"""
LeetCode #853 - Car Fleet
Difficulty: Medium
Category: Stack
URL: https://leetcode.com/problems/car-fleet/

QUESTION:
    Return number of car fleets that arrive at the destination.
"""

def car_fleet_stack(target: int, position: list[int], speed: list[int]) -> int:
    """
    Sort by position + monotonic stack of times

    Args:
        target: Target integer value.
        position: List of car positions on a road.
        speed: Speed (list[int]).

    Returns:
        Integer result for the problem.
    """
    cars = sorted(zip(position, speed), reverse=True)  # Closest to target first
    stack = []  # Time to reach target for fleet leaders
    for pos, spd in cars:  # Process from target backward
        time = (target - pos) / spd  # Time this car needs
        if not stack or time > stack[-1]:  # Slower than fleet ahead → new fleet
            stack.append(time)
    return len(stack)  # Number of fleets


# Best solution alias — used when this file is run directly
car_fleet = car_fleet_stack

if __name__ == "__main__":
    print("Running BEST solution: car_fleet_stack\n")
    result = car_fleet(12, [10,8,0,5,3], [2,4,1,1,3])
    print(f"  fleets={result}  [{'PASS' if result == 3 else 'FAIL'}]")
