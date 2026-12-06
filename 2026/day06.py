from sys import stdin
from collections import defaultdict

graph = defaultdict(set)

for line in stdin:
    u, vs = line.split("-")
    vs = vs.split(",")
    u, vs = int(u), [int(v) for v in vs]

    graph[u].update(vs)
    for v in vs:
        graph[v].add(u)


edge = set()
remaining = set(graph)

layers = []

while len(remaining) > 0:
    found = set()

    for u in remaining:
        is_edge = len(graph[u]) <= 3
        is_touching = any(v in edge for v in graph[u])
        if is_edge or is_touching: found.add(u)

    edge |= found
    remaining -= found
    layers.append(found)

print("Part 1:", *layers[-1])

W = 2 * len(layers) - 1
grid = [[None for c in range(W)] for r in range(W)]


def find_corner(anchor):
    if anchor is None:
        return next(u for u in layer if len(graph[u]) == 2)

    return next(u for u in layer if anchor in graph[u])

anchorA, anchorB = None, None
for l in range(len(layers)):
    layer = layers[l]

    if len(layer) == 1:
        grid[W//2][W//2] = list(layer)[0]
        break

    order = [find_corner(anchorA)]
    for _ in range(len(layer)-1):
        prev = order[-1]
        for adj in graph[prev]:
            if adj in layer and adj not in order:
                order.append(adj)
                break

    # align; might be reversed
    if not anchorB in graph[order[1]]:
        order = [order[0]] + list(reversed(order[1:]))

    minR, minC, maxR, maxC = l, l, W-l-1, W-l-1
    dr, dc = (1, 0)

    r, c = minR, minC # TODO find aligned offset
    for i in range(len(order)):
        grid[r][c] = order[i]

        nr, nc = r + dr, c + dc
        if nr < minR or nr > maxR or nc < minC or nc > maxC:
            dc, dr = dr, -dc
        r, c = r + dr, c + dc

    anchorA, anchorB = order[1], order[2]

# verify grid
uniq = set()
for r in range(W):
    for c in range(W):
        for dr, dc in [(1, 0), (0, 1), (-1, 0), (0, -1)]:
            nr, nc = r+dr, c+dc
            if nr < 0 or nr >= W or nc < 0 or nc >= W: continue
            assert grid[nr][nc] in graph[grid[r][c]], f"{grid[r][c]} not connected to {grid[nr][nc]}"
        uniq.add(grid[r][c])
assert len(uniq) == len(graph), f"grid has {len(uniq)} unique, graph has {len(graph)} unique"

def rot_90(l): return [list(reversed(x)) for x in zip(*l)]
def mirror_hor(l): return [list(reversed(x)) for x in l]
def mirror_ver(l): return list(reversed(l))

def all_orientations(l):
    for base in (l, mirror_hor(l)):
        for _ in range(4):
            yield base
            base = rot_90(base)

targets = {1: (47, 30), 2: (29, 59), 3: (56, 35)}

for g in all_orientations(grid):
    pos = {g[r][c]: (r, c) for r in range(W) for c in range(W)}

    # translation needed
    tx = targets[1][0] - pos[1][0]
    ty = targets[1][1] - pos[1][1]

    # same translation work for 2,3?
    if all((pos[k][0] + tx, pos[k][1] + ty) == targets[k] for k in (2, 3)):
        x, y = pos[2026]
        print("Part 2:", f"{x + tx},{y + ty}")
        break
