def manhattan(a, b):
    return abs(a[0] - b[0]) + abs(a[1] - b[1]) + abs(a[2] - b[2])


def get_neighbors(state, floors):
    r, c, f = state
    rows, cols = len(floors[0]), len(floors[0][0])
    num_floors = len(floors)

    neighbors = []

    for dr, dc in [(-1,0),(1,0),(0,-1),(0,1)]:
        nr, nc = r + dr, c + dc
        if 0 <= nr < rows and 0 <= nc < cols:
            if floors[f][nr][nc] != '#':
                neighbors.append((nr, nc, f))

    if floors[f][r][c] in ['@', 'L']:
        for nf in [f - 1, f + 1]:
            if 0 <= nf < num_floors:
                if floors[nf][r][c] != '#':
                    neighbors.append((r, c, nf))

    return neighbors


def reconstruct(parent, start, goal):
    path = []
    cur = goal
    while cur != start:
        path.append(cur)
        cur = parent[cur]
    path.append(start)
    return path[::-1]
