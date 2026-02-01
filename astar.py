import time
import heapq
from utils import manhattan, get_neighbors, reconstruct

def cell_cost(floors, state):
    r, c, f = state
    if floors[f][r][c] == '@':
        return 3
    if floors[f][r][c] == 'L':
        return 2
    return 1


def astar(floors, start, goals):
    goals = []
    for f in range(len(floors)):
        for r in range(len(floors[0])):
            for c in range(len(floors[0][0])):
                if floors[f][r][c] == 'E':
                    goals.append((r, c, f))

    pq = []
    heapq.heappush(pq, (0, start))

    g_cost = {start: 0}
    parent = {}
    nodes = 0

    start_time = time.time()

    while pq:
        _, state = heapq.heappop(pq)
        nodes += 1

        r, c, f = state
        if floors[f][r][c] == 'E':
            return reconstruct(parent, start, state), g_cost[state], nodes, time.time() - start_time

        for nb in get_neighbors(state, floors):
            new_g = g_cost[state] + cell_cost(floors, nb)

            if nb not in g_cost or new_g < g_cost[nb]:
                g_cost[nb] = new_g
                parent[nb] = state
                h = min(manhattan(nb, g) for g in goals)
                heapq.heappush(pq, (new_g + h, nb))

    return None, None, nodes, None
