import time
import heapq
from utils import manhattan, get_neighbors, reconstruct

def best_first(floors, start, goals):
    pq = []
    heapq.heappush(pq, (0, start))
    visited = set([start])
    parent = {}
    nodes = 0

    start_time = time.time()

    while pq:
        _, state = heapq.heappop(pq)
        nodes += 1

        r, c, f = state
        if floors[f][r][c] == 'E':
            return reconstruct(parent, start, state), nodes, time.time() - start_time

        for nb in get_neighbors(state, floors):
            if nb not in visited:
                visited.add(nb)
                parent[nb] = state
                h = min(manhattan(nb, g) for g in goals)
                heapq.heappush(pq, (h, nb))

    return None, nodes, None
