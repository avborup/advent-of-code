from collections import deque
from sys import stdin
from heapq import heappush, heappop


def mk_grid(s):
    return {
        (r, c): ch
        for r, line in enumerate(s.splitlines())
        for c, ch in enumerate(line.strip())
    }

grids = [mk_grid(s) for s in stdin.read().strip().split("\n\n")]

dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]

def neighbors(robots, grid):
    for dr, dc in dirs:
        yield tuple(
            (r + dr, c + dc) if grid.get((r + dr, c + dc), "#") != "#" else (r, c)
            for r, c in robots
        )

def shelter_dists(grid):
    dist = {pos: 0 for pos, ch in grid.items() if ch == "S"}
    queue = deque(dist)

    while queue:
        r, c = queue.popleft()
        for dr, dc in dirs:
            adj = (r + dr, c + dc)
            if grid.get(adj, "#") != "#" and adj not in dist:
                dist[adj] = dist[(r, c)] + 1
                queue.append(adj)

    return dist

def a_star(start, grid):
    h = shelter_dists(grid)

    def weight(robots):
        return max(h[pos] for pos in robots)

    pq = [(weight(start), 0, start)]
    best = {start: 0}

    while pq:
        _, dist, robots = heappop(pq)

        if dist > best[robots]: continue

        if all(grid[pos] == "S" for pos in robots):
            return dist

        for adj in neighbors(robots, grid):
            if best.get(adj, float("inf")) > dist + 1:
                best[adj] = dist + 1
                heappush(pq, (dist + 1 + weight(adj), dist + 1, adj))

part1, part2 = 1, 1
for grid in grids:
    robots = tuple(pos for pos, ch in grid.items() if ch == "@")

    part1 *= sum(a_star((pos,), grid) for pos in robots)
    part2 *= a_star(robots, grid)

print("Part 1:", part1)
print("Part 2:", part2)
