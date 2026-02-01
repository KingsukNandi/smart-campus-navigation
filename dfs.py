import time
from utils import get_neighbors, reconstruct

def dfs(floors, start):
    stack = [start]
    visited = set([start])
    parent = {}
    nodes = 0

    start_time = time.time()

    while stack:
        state = stack.pop()
        nodes += 1
        r, c, f = state

        if floors[f][r][c] == 'E':
            return reconstruct(parent, start, state), nodes, time.time() - start_time

        for nb in get_neighbors(state, floors):
            if nb not in visited:
                visited.add(nb)
                parent[nb] = state
                stack.append(nb)

    return None, nodes, None
