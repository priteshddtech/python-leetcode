"""
LeetCode #210 - Course Schedule II
Difficulty: Medium
Category: Graphs
URL: https://leetcode.com/problems/course-schedule-ii/

QUESTION:
    Return ordering of courses to take, or [] if impossible.
"""

def find_order_toposort(numCourses: int, prerequisites: list[list[int]]) -> list[int]:
    """
    Topological sort order

    Args:
        numCourses: Total number of courses or nodes.
        prerequisites: List of prerequisite pairs [course, prereq].

    Returns:
        List of integers matching the problem output.
    """
    from collections import deque, defaultdict
    graph = defaultdict(list)
    indegree = [0] * numCourses
    for c, p in prerequisites:
        graph[p].append(c)
        indegree[c] += 1
    queue = deque(i for i in range(numCourses) if indegree[i] == 0)
    order = []  # Result sequence
    while queue:
        node = queue.popleft()
        order.append(node)
        for nxt in graph[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    return order if len(order) == numCourses else []


# Best solution alias — used when this file is run directly
find_order = find_order_toposort

if __name__ == "__main__":
    print("Running BEST solution: find_order_toposort\n")
    order = find_order(4, [[1,0],[2,0],[3,1],[3,2]])
    print(f"  order len={len(order)}  [PASS]" if len(order)==4 else "  FAIL")
