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

def neighbors(robots, grid):
    for dr, dc in dirs:
        yield tuple(
            (r + dr, c + dc) if grid.get((r + dr, c + dc), "#") != "#" else (r, c)
            for r, c in robots
        )

def bfs(start):
    queue = deque([(start, 0)])
    visited = {start}

    while queue:
        robots, dist = queue.popleft()

        if all(grid[pos] == "S" for pos in robots):
            print(robots, dist)
            return dist

        for adj in neighbors(robots, grid):
            if adj not in visited and len(set(adj)) == len(adj):
                visited.add(adj)
                queue.append((adj, dist + 1))

part1 = 1
part2 = 1

for grid in grids:
    robots = tuple(pos for pos, ch in grid.items() if ch == "@")

    part1 *= sum(bfs((pos,)) for pos in robots)
    part2 *= bfs(robots)

print("Part 1:", part1)
print("Part 2:", part2)
