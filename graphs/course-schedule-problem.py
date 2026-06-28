"""
LeetCode #207 - Course Schedule
Difficulty: Medium
Category: Graphs
URL: https://leetcode.com/problems/course-schedule/

QUESTION:
    Return true if you can finish all courses (no cycle in prerequisites).
"""

def can_finish_toposort(numCourses: int, prerequisites: list[list[int]]) -> bool:
    """
    Kahn's topological sort BFS

    Args:
        numCourses: Total number of courses or nodes.
        prerequisites: List of prerequisite pairs [course, prereq].

    Returns:
        True if the condition holds; otherwise False.
    """
    from collections import deque, defaultdict
    graph = defaultdict(list)  # course -> prerequisites needed first
    indegree = [0] * numCourses  # Incoming edges
    for course, pre in prerequisites:
        graph[pre].append(course)  # pre before course
        indegree[course] += 1
    queue = deque(i for i in range(numCourses) if indegree[i] == 0)  # No prereqs
    taken = 0  # Courses completed
    while queue:
        node = queue.popleft()
        taken += 1
        for nxt in graph[node]:
            indegree[nxt] -= 1
            if indegree[nxt] == 0:
                queue.append(nxt)
    return taken == numCourses  # All courses if no cycle


# Best solution alias — used when this file is run directly
can_finish = can_finish_toposort

if __name__ == "__main__":
    print("Running BEST solution: can_finish_toposort\n")
    print(f"  can finish={can_finish(2,[[1,0]])}  [PASS]" if can_finish(2,[[1,0]]) else "  FAIL")
    print(f"  cycle={can_finish(2,[[1,0],[0,1]])}  [PASS]" if not can_finish(2,[[1,0],[0,1]]) else "  FAIL")
