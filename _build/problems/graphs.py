PROBLEMS = [
    {
        "category": "graphs",
        "category_label": "Graphs",
        "slug": "number-of-islands-problem",
        "number": 200,
        "title": "Number of Islands",
        "difficulty": "Medium",
        "url_slug": "number-of-islands",
        "question": """Count islands of '1's surrounded by water in 2D grid.""",
        "best": "num_islands_dfs",
        "alias": "num_islands",
        "solutions": [
            {"code": '''def num_islands_dfs(grid: list[list[str]]) -> int:
    """Solution 1: DFS flood fill (BEST)."""
    if not grid:
        return 0
    rows, cols = len(grid), len(grid[0])
    count = 0  # Island counter

    def dfs(r, c):
        if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] != "1":
            return
        grid[r][c] = "0"  # Sink visited land
        dfs(r+1,c); dfs(r-1,c); dfs(r,c+1); dfs(r,c-1)  # Explore neighbors

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == "1":  # New island found
                count += 1
                dfs(r, c)
    return count'''},
        ],
        "test_runner": '''grid = [["1","1","0","0","0"],["1","1","0","0","0"],["0","0","1","0","0"],["0","0","0","1","1"]]
print(f"  islands={num_islands(grid)}  [PASS]" if num_islands([r[:] for r in grid])==3 else "  FAIL")''',
    },
    {
        "category": "graphs",
        "category_label": "Graphs",
        "slug": "clone-graph-problem",
        "number": 133,
        "title": "Clone Graph",
        "difficulty": "Medium",
        "url_slug": "clone-graph",
        "question": """Return a deep copy of an undirected graph.""",
        "best": "clone_graph_dfs",
        "alias": "clone_graph",
        "solutions": [
            {"code": '''class GraphNode:
    def __init__(self, val=0, neighbors=None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []


def clone_graph_dfs(node: GraphNode) -> GraphNode:
    """Solution 1: DFS with old→new map (BEST)."""
    if not node:
        return None
    clones = {}  # original -> copy

    def dfs(n):
        if n in clones:
            return clones[n]
        copy = GraphNode(n.val)  # Create copy node
        clones[n] = copy
        for nei in n.neighbors:  # Clone neighbors
            copy.neighbors.append(dfs(nei))
        return copy

    return dfs(node)'''},
        ],
        "test_runner": '''n1 = GraphNode(1); n2 = GraphNode(2)
n1.neighbors = [n2]; n2.neighbors = [n1]
copy = clone_graph(n1)
print(f"  cloned val={copy.val}, neighbors={len(copy.neighbors)}  [PASS]" if copy.val==1 and copy.neighbors[0].val==2 else "  FAIL")''',
    },
    {
        "category": "graphs",
        "category_label": "Graphs",
        "slug": "max-area-of-island-problem",
        "number": 695,
        "title": "Max Area of Island",
        "difficulty": "Medium",
        "url_slug": "max-area-of-island",
        "question": """Return maximum area of an island in binary grid.""",
        "best": "max_area_of_island_dfs",
        "alias": "max_area_of_island",
        "solutions": [
            {"code": '''def max_area_of_island_dfs(grid: list[list[int]]) -> int:
    """Solution 1: DFS area count (BEST)."""
    rows, cols = len(grid), len(grid[0])
    best = 0  # Largest island

    def dfs(r, c):
        if r < 0 or c < 0 or r >= rows or c >= cols or grid[r][c] == 0:
            return 0
        grid[r][c] = 0  # Mark visited
        return 1 + dfs(r+1,c) + dfs(r-1,c) + dfs(r,c+1) + dfs(r,c-1)

    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 1:
                best = max(best, dfs(r, c))
    return best'''},
        ],
        "test_runner": '''grid = [[1,1,0,0,0],[1,1,0,0,0],[0,0,0,1,1]]
result = max_area_of_island(grid)
print(f"  max area={result}  [{'PASS' if result==4 else 'FAIL'}]")''',
    },
    {
        "category": "graphs",
        "category_label": "Graphs",
        "slug": "pacific-atlantic-water-flow-problem",
        "number": 417,
        "title": "Pacific Atlantic Water Flow",
        "difficulty": "Medium",
        "url_slug": "pacific-atlantic-water-flow",
        "question": """Cells that can flow to both Pacific and Atlantic oceans.""",
        "best": "pacific_atlantic_dfs",
        "alias": "pacific_atlantic",
        "solutions": [
            {"code": '''def pacific_atlantic_dfs(heights: list[list[int]]) -> list[list[int]]:
    """Solution 1: Reverse DFS from both oceans (BEST)."""
    if not heights:
        return []
    rows, cols = len(heights), len(heights[0])
    pac, atl = set(), set()  # Reachable from each ocean

    def dfs(r, c, visited):
        visited.add((r, c))
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and (nr, nc) not in visited:
                if heights[nr][nc] >= heights[r][c]:  # Can flow uphill in reverse
                    dfs(nr, nc, visited)

    for c in range(cols):  # Pacific top row + Atlantic bottom row
        dfs(0, c, pac); dfs(rows-1, c, atl)
    for r in range(rows):  # Pacific left col + Atlantic right col
        dfs(r, 0, pac); dfs(r, cols-1, atl)
    return [[r, c] for r, c in pac & atl]  # Intersection'''},
        ],
        "test_runner": '''heights = [[1,2,2,3,5],[3,2,3,4,4],[2,4,5,3,1],[6,7,1,4,5],[5,1,1,2,4]]
result = pacific_atlantic(heights)
print(f"  cells={len(result)}  [PASS]" if len(result)==7 else "  FAIL")''',
    },
    {
        "category": "graphs",
        "category_label": "Graphs",
        "slug": "surrounded-regions-problem",
        "number": 130,
        "title": "Surrounded Regions",
        "difficulty": "Medium",
        "url_slug": "surrounded-regions",
        "question": """Capture 'O' regions completely surrounded by 'X'.""",
        "best": "solve_surrounded_dfs",
        "alias": "solve",
        "solutions": [
            {"code": '''def solve_surrounded_dfs(board: list[list[str]]) -> None:
    """Solution 1: Mark border-connected O's then flip (BEST)."""
    if not board:
        return
    rows, cols = len(board), len(board[0])

    def dfs(r, c):
        if r < 0 or c < 0 or r >= rows or c >= cols or board[r][c] != "O":
            return
        board[r][c] = "T"  # Temp mark safe O
        dfs(r+1,c); dfs(r-1,c); dfs(r,c+1); dfs(r,c-1)

    for r in range(rows):  # Border cells
        dfs(r, 0); dfs(r, cols-1)
    for c in range(cols):
        dfs(0, c); dfs(rows-1, c)
    for r in range(rows):  # Flip remaining
        for c in range(cols):
            if board[r][c] == "O":
                board[r][c] = "X"
            elif board[r][c] == "T":
                board[r][c] = "O"'''},
        ],
        "test_runner": '''board = [["X","X","X","X"],["X","O","O","X"],["X","X","O","X"],["X","O","X","X"]]
solve(board)
print(f"  solved center O  [{'PASS' if board[1][1]=='X' else 'FAIL'}]")''',
    },
    {
        "category": "graphs",
        "category_label": "Graphs",
        "slug": "rotting-oranges-problem",
        "number": 994,
        "title": "Rotting Oranges",
        "difficulty": "Medium",
        "url_slug": "rotting-oranges",
        "question": """Return minutes until no fresh orange remains, or -1 if impossible.""",
        "best": "oranges_rotting_bfs",
        "alias": "oranges_rotting",
        "solutions": [
            {"code": '''def oranges_rotting_bfs(grid: list[list[int]]) -> int:
    """Solution 1: Multi-source BFS (BEST)."""
    from collections import deque
    rows, cols = len(grid), len(grid[0])
    queue = deque()  # Rotten oranges
    fresh = 0  # Count fresh
    for r in range(rows):
        for c in range(cols):
            if grid[r][c] == 2:
                queue.append((r, c, 0))  # (row, col, minute)
            elif grid[r][c] == 1:
                fresh += 1
    minutes = 0
    while queue:
        r, c, t = queue.popleft()
        minutes = max(minutes, t)
        for dr, dc in ((1,0),(-1,0),(0,1),(0,-1)):
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols and grid[nr][nc] == 1:
                grid[nr][nc] = 2  # Rot
                fresh -= 1
                queue.append((nr, nc, t + 1))
    return minutes if fresh == 0 else -1'''},
        ],
        "test_runner": '''grid = [[2,1,1],[1,1,0],[0,1,1]]
print(f"  minutes={oranges_rotting([r[:] for r in grid])}  [PASS]" if oranges_rotting([[2,1,1],[1,1,0],[0,1,1]])==4 else "  FAIL")''',
    },
    {
        "category": "graphs",
        "category_label": "Graphs",
        "slug": "course-schedule-problem",
        "number": 207,
        "title": "Course Schedule",
        "difficulty": "Medium",
        "url_slug": "course-schedule",
        "question": """Return true if you can finish all courses (no cycle in prerequisites).""",
        "best": "can_finish_toposort",
        "alias": "can_finish",
        "solutions": [
            {"code": '''def can_finish_toposort(numCourses: int, prerequisites: list[list[int]]) -> bool:
    """Solution 1: Kahn's topological sort BFS (BEST)."""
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
    return taken == numCourses  # All courses if no cycle'''},
        ],
        "test_runner": '''print(f"  can finish={can_finish(2,[[1,0]])}  [PASS]" if can_finish(2,[[1,0]]) else "  FAIL")
print(f"  cycle={can_finish(2,[[1,0],[0,1]])}  [PASS]" if not can_finish(2,[[1,0],[0,1]]) else "  FAIL")''',
    },
    {
        "category": "graphs",
        "category_label": "Graphs",
        "slug": "course-schedule-ii-problem",
        "number": 210,
        "title": "Course Schedule II",
        "difficulty": "Medium",
        "url_slug": "course-schedule-ii",
        "question": """Return ordering of courses to take, or [] if impossible.""",
        "best": "find_order_toposort",
        "alias": "find_order",
        "solutions": [
            {"code": '''def find_order_toposort(numCourses: int, prerequisites: list[list[int]]) -> list[int]:
    """Solution 1: Topological sort order (BEST)."""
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
    return order if len(order) == numCourses else []'''},
        ],
        "test_runner": '''order = find_order(4, [[1,0],[2,0],[3,1],[3,2]])
print(f"  order len={len(order)}  [PASS]" if len(order)==4 else "  FAIL")''',
    },
    {
        "category": "graphs",
        "category_label": "Graphs",
        "slug": "redundant-connection-problem",
        "number": 684,
        "title": "Redundant Connection",
        "difficulty": "Medium",
        "url_slug": "redundant-connection",
        "question": """Return edge that can be removed to make tree valid (one extra edge).""",
        "best": "find_redundant_uf",
        "alias": "find_redundant",
        "solutions": [
            {"code": '''def find_redundant_uf(edges: list[list[int]]) -> list[int]:
    """Solution 1: Union-Find (BEST)."""
    parent = {}  # node -> parent in DSU

    def find(x):
        parent.setdefault(x, x)
        if parent[x] != x:
            parent[x] = find(parent[x])  # Path compression
        return parent[x]

    for u, v in edges:  # Process in order
        pu, pv = find(u), find(v)
        if pu == pv:  # Already connected — redundant edge
            return [u, v]
        parent[pu] = pv  # Union
    return []'''},
        ],
        "test_runner": '''print(f"  redundant={find_redundant([[1,2],[1,3],[2,3]])}  [PASS]" if find_redundant([[1,2],[1,3],[2,3]])==[2,3] else "  FAIL")''',
    },
    {
        "category": "graphs",
        "category_label": "Graphs",
        "slug": "word-ladder-problem",
        "number": 127,
        "title": "Word Ladder",
        "difficulty": "Hard",
        "url_slug": "word-ladder",
        "question": """Shortest transformation sequence from beginWord to endWord using wordList.""",
        "best": "ladder_length_bfs",
        "alias": "ladder_length",
        "solutions": [
            {"code": '''def ladder_length_bfs(beginWord: str, endWord: str, wordList: list[str]) -> int:
    """Solution 1: BFS shortest path (BEST)."""
    from collections import deque
    word_set = set(wordList)  # O(1) lookup
    if endWord not in word_set:
        return 0
    queue = deque([(beginWord, 1)])  # (word, sequence length)
    while queue:
        word, length = queue.popleft()
        if word == endWord:
            return length
        for i in range(len(word)):  # Try each position
            for c in "abcdefghijklmnopqrstuvwxyz":  # Try each letter
                nxt = word[:i] + c + word[i+1:]
                if nxt in word_set:
                    word_set.remove(nxt)  # Avoid revisit
                    queue.append((nxt, length + 1))
    return 0'''},
        ],
        "test_runner": '''words = ["hot","dot","dog","lot","log","cog"]
print(f"  ladder={ladder_length('hit','cog',words)}  [PASS]" if ladder_length("hit","cog",words)==5 else "  FAIL")''',
    },
]
