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

INF = float("inf")


def bfs_mundane(start, goal, room):
    queue = deque([(start, 0)])
    visited = {start}
    while queue:
        pos, cost = queue.popleft()
        if pos == goal:
            return cost
        for dr, dc in dirs:
            new_pos = (pos[0] + dr, pos[1] + dc)
            if new_pos in mundane[room] and mundane[room][new_pos] != "#" and new_pos not in visited:
                visited.add(new_pos)
                queue.append((new_pos, cost + 1))
    return float("inf")

mundane_costs = {}
for room in mundane:
    for start, end in combinations(sides, 2):
        if (cost := bfs_mundane(sides[start], sides[end], room)) < float("inf"):
            mundane_costs[(room, start, end)] = cost
            mundane_costs[(room, end, start)] = cost


@cache
def crossing_costs(level, room, ent):
    if level == 9:
        return {
            ext: mundane_costs[(room, ent, ext)]
            for ext in dirs
            if (room, ent, ext) in mundane_costs
        }

    def neighbours(state):
        pos, cell_ent = state
        if pos not in recursive[room]:
            return
        for cell_ext in dirs:
            if cell_ext == cell_ent: continue
            rec_kind = recursive[room][pos]
            w = crossing_costs(level + 1, rec_kind, cell_ent).get(cell_ext)
            if w is None: continue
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
            if d + w < dist.get(nxt, INF):
                dist[nxt] = d + w
                heappush(pq, (d + w, nxt))
    return dist

print("Part 1:", crossing_costs(0, "T", L)[R])
