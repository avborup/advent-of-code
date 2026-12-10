from collections import deque
from sys import stdin

grid = {
    (r, c): set("|-F7LJ") if ch == "." else {ch}
    for r, line in enumerate(stdin)
    for c, ch in enumerate(line.strip())
}
RIGHT, BELOW, LEFT, ABOVE = dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
links = { "|": (ABOVE, BELOW), "-": (LEFT, RIGHT), "F": (BELOW, RIGHT),
          "7": (BELOW, LEFT), "L": (ABOVE, RIGHT), "J": (ABOVE, LEFT), "#": () }
costs = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}


def neighbors(pos, offsets=dirs):
    return [(pos[0] + dr, pos[1] + dc) for dr, dc in offsets]


def find_incompatible(grid, pos):
    removed = set()

    for adj in neighbors(pos):
        adj_opts = grid[adj] if adj in grid else {"#"}

        if len(adj_opts) != 1: continue

        adj_shape, = adj_opts
        points_here = pos in neighbors(adj, links[adj_shape])

        for shape in grid[pos]:
            points_back = adj in neighbors(pos, links[shape])
            if points_here != points_back:
                removed.add(shape)

    return removed


def resolve_wires(grid):
    queue = deque(pos for pos, opts in grid.items() if len(opts) > 1)

    while queue:
        pos = queue.popleft()
        removed = find_incompatible(grid, pos)
        if not removed:
            continue

        grid[pos] -= removed

        for adj in neighbors(pos):
            if adj not in grid or len(grid[adj]) <= 1:
                continue
            if adj not in queue:
                queue.append(adj)


def follow_path(grid, prev, cur):
    length = 1

    while cur in grid and len(grid[cur]) == 1:
        shape = next(iter(grid[cur]))
        linked = neighbors(cur, links[shape])

        if prev not in linked:
            return cur, 0

        a, b = linked
        nxt = b if a == prev else a

        prev, cur = cur, nxt
        length += 1

    return cur, length


def prune_short_loops(grid):
    wire_count = sum(opts != {"#"} for opts in grid.values())
    removals = []

    for start, opts in grid.items():
        if len(opts) <= 1:
            continue

        removed = set()
        adjacent = neighbors(start)

        for adj in adjacent:
            end, length = follow_path(grid, start, adj)
            if length <= 1: continue
            if end not in adjacent: continue

            loop_size = length + 1
            if loop_size >= wire_count: continue

            for shape in opts:
                linked = neighbors(start, links[shape])
                if end in linked:
                    removed.add(shape)

        if removed:
            removals.append((start, removed))

    for pos, removed in removals:
        grid[pos] -= removed

    return bool(removals)


def print_time(grid):
    total = 0
    for (r, c), opts in grid.items():
        if len(opts) != 1 or opts == {"#"}: continue
        shape = next(iter(opts))
        total += costs[shape] * (1 + r + 1000 * c)
    return total


resolve_wires(grid)
print("Part 1:", print_time(grid))

while prune_short_loops(grid):
    resolve_wires(grid)

print("Part 2:", print_time(grid))
