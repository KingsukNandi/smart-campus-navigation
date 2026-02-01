from bfs import bfs
from dfs import dfs
from best_first import best_first
from astar import astar

def print_path_on_map(floors, path):
    maps = []
    for floor in floors:
        maps.append([row[:] for row in floor])

    for r, c, f in path:
        if maps[f][r][c] not in ['E', '@', 'L']:
            maps[f][r][c] = '*'

    for f in range(len(maps)):
        print("\nFloor", f)
        for row in maps[f]:
            print("".join(row))

def load_floors(file_names):
    floors = []
    for file in file_names:
        with open(file) as f:
            floors.append([list(line.rstrip()) for line in f])
    return floors

def find_goals(floors):
    goals = []
    for f in range(len(floors)):
        for r in range(len(floors[0])):
            for c in range(len(floors[0][0])):
                if floors[f][r][c] == 'E':
                    goals.append((r, c, f))
    return goals

def print_result(name, path, cost, nodes, time_taken):
    print(f"\n{name}")
    print("-" * len(name))
    if path is None:
        print("No path found")
        print("Nodes expanded:", nodes)
        return

    print("Path length:", len(path))
    if cost is not None:
        print("Total cost:", cost)
    print("Nodes expanded:", nodes)
    #print("Execution time:", round(time_taken, 5), "seconds")

def is_valid_start(floors, start):
    r, c, f = start
    if f < 0 or f >= len(floors):
        return False, "Invalid floor number"

    if r < 0 or r >= len(floors[0]) or c < 0 or c >= len(floors[0][0]):
        return False, "Start position out of bounds"

    if floors[f][r][c] == '#':
        return False, "Start position is a wall (#), not walkable"

    return True, None

def main():
    floor_files = [
        "maps/floor_0.txt",
        "maps/floor_1.txt",
        "maps/floor_2.txt",
        "maps/floor_3.txt"
    ]

    floors = load_floors(floor_files)
    goals = find_goals(floors)

    start = (12, 26, 3)
    valid, reason = is_valid_start(floors, start)
    if not valid:
        print("Invalid start position!")
        print("Reason:", reason)
        return

    print("Start:", start)
    print("Goals:", goals)

    path, nodes, t = bfs(floors, start)
    print_result("BFS", path, None, nodes, t)

    path, nodes, t = dfs(floors, start)
    print_result("DFS", path, None, nodes, t)

    path, nodes, t = best_first(floors, start, goals)
    print_result("Best-First Search", path, None, nodes, t)

    path, cost, nodes, t = astar(floors, start, goals)
    print_result("A* Search", path, cost, nodes, t)


if __name__ == "__main__":
    main()
