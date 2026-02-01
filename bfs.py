from collections import deque
import time

def load_floors(file_names):
    floors = []
    for file in file_names:
        with open(file) as f:
            floors.append([list(line.rstrip()) for line in f])
    return floors

def bfs(floors, start):
    rows, cols = len(floors[0]), len(floors[0][0])
    num_floors = len(floors)

    queue = deque()
    queue.append(start)

    visited = set()
    visited.add(start)

    parent = {}
    nodes_expanded = 0

    start_time = time.time()

    while queue:
        r, c, f = queue.popleft()
        nodes_expanded += 1

        if floors[f][r][c] == 'E':
            end_time = time.time()
            return reconstruct_path(parent, start, (r, c, f)), nodes_expanded, end_time - start_time

        for dr, dc in [(-1,0), (1,0), (0,-1), (0,1)]:
            nr, nc = r + dr, c + dc
            if 0 <= nr < rows and 0 <= nc < cols:
                if floors[f][nr][nc] != '#':
                    state = (nr, nc, f)
                    if state not in visited:
                        visited.add(state)
                        parent[state] = (r, c, f)
                        queue.append(state)

        if floors[f][r][c] in ['@', 'L']:
            for nf in [f - 1, f + 1]:
                if 0 <= nf < num_floors:
                    if floors[nf][r][c] != '#':
                        state = (r, c, nf)
                        if state not in visited:
                            visited.add(state)
                            parent[state] = (r, c, f)
                            queue.append(state)

    return None, nodes_expanded, None

def reconstruct_path(parent, start, goal):
    path = []
    cur = goal
    while cur != start:
        path.append(cur)
        cur = parent[cur]
    path.append(start)
    path.reverse()
    return path
