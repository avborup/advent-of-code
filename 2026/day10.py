from collections import deque
from sys import stdin


def mk_grid(s):
    return {
        (r, c): ch
        for r, line in enumerate(s.splitlines())
        for c, ch in enumerate(line.strip())
    }

grids = [mk_grid(s) for s in stdin.read().strip().split("\n\n")]

RIGHT, BELOW, LEFT, ABOVE = dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]

def neighbors(pos):
    r, c = pos
    return [(r + dr, c + dc) for dr, dc in dirs if (r + dr, c + dc) in grid]


def bfs(start):
    queue = deque([(start, 0)])
    visited = {start}

    while queue:
        pos, dist = queue.popleft()

        if grid[pos] == "S":
            return dist

        for adj in neighbors(pos):
            if adj not in visited and grid[adj] != "#":
                visited.add(adj)
                queue.append((adj, dist + 1))

part1 = 1

for grid in grids:
    total = 0
    for pos, ch in grid.items():
        if ch == "@":
            total += bfs(pos)

    part1 *= total

print("Part 1:", part1)

