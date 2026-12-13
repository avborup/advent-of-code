from sys import stdin
import re
from functools import cache
from collections import deque
from itertools import combinations
from heapq import heappush, heappop


H, W = 0, 0

def read_grid(s):
    global H, W
    grid = {}
    for r, row in enumerate(s.strip().splitlines()):
        for c, ch in enumerate(row):
            grid[(r, c)] = ch
            H, W = max(H, r + 1), max(W, c + 1)
    return grid

recursive, mundane = {}, {}
for rs in stdin.read().strip().split("\n\n\n"):
    header, rec, mund = rs.split("\n\n")
    room = re.search(r'Room "(\w+)"', header).group(1)
    recursive[room] = read_grid(rec)
    mundane[room] = read_grid(mund)


U, D, L, R = dirs = (-1, 0), (1, 0), (0, -1), (0, 1)

def add(p, d):
    return (p[0] + d[0], p[1] + d[1])

sides = {L: (H // 2, 0), R: (H // 2, W - 1), U: (0, W // 2), D: (H - 1, W // 2)}
opp = {U: D, D: U, L: R, R: L}
outside = {b: add(sides[b], b) for b in dirs}

@cache
def crossing_costs(level, room, ent):
    if level == 9:
        grid = mundane[room]
        cross = lambda kind, cell_ent: {d: 0 for d in dirs} if kind == "." else {}
    else:
        grid = recursive[room]
        cross = lambda kind, cell_ent: crossing_costs(level + 1, kind, cell_ent)

    def neighbours(state):
        pos, cell_ent = state
        if pos not in grid:
            return
        for cell_ext, w in cross(grid[pos], cell_ent).items():
            if cell_ext != cell_ent:
                yield (add(pos, cell_ext), opp[cell_ext]), w + 1

    dist = dijkstra((sides[ent], ent), neighbours)

    return {
        ext: dist[(outside[ext], opp[ext])] - 1
        for ext in dirs
        if ext != ent and (outside[ext], opp[ext]) in dist
    }

def dijkstra(start, neighbours):
    dist = {start: 0}
    pq = [(0, start)]
    while pq:
        d, state = heappop(pq)
        if d > dist[state]:
            continue
        for nxt, w in neighbours(state):
            if d + w < dist.get(nxt, float("inf")):
                dist[nxt] = d + w
                heappush(pq, (d + w, nxt))
    return dist

print("Part 1:", crossing_costs(0, "T", L)[R])
