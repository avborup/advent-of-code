from sys import stdin
from functools import cache
import numpy as np

tree = dict()
rows = []
uniq = set()
for line in stdin:
    target, instr = line.strip().split(" is ")

    if instr.startswith("at "):
        coord = instr.strip("at ")
        x, y = coord.split(",")
        where = ("at", int(x), int(y))
    elif "from" in instr:
        coord, foo = instr.split(" from ")
        x, y = coord.split(",")
        where = ("from", int(x), int(y), foo)
        uniq.add(foo)
    elif "between" in instr:
        haha = instr.strip("between ")
        foo, bar = haha.split(" and ")
        where = ("between", foo, bar)
        uniq.update([foo, bar])

    tree[target] = where
    rows.append((target, where))
    uniq.add(target)

@cache
def find(target):
    where = tree[target]

    if where[0] == "at":
        return (where[1], where[2])

    if where[0] == "from":
        fx, fy = find(where[3])
        dx, dy = where[1], where[2]
        return (fx+dx, fy+dy)

    if where[0] == "between":
        ax, ay = find(where[1])
        bx, by = find(where[2])
        return ((ax+bx)//2, (ay+by)//2)

print("Part 1:", ",".join(str(x) for x in find("SHOVEL")))

idx = {t: 2*i for i, t in enumerate(uniq)}
N = len(idx)*2

matrix = []
sols = []


for target, where in rows:
    x_row, x_res = [0] * N, 0
    y_row, y_res = [0] * N, 0

    if where[0] == "at":
        x_row[idx[target]] = 1
        x_res = where[1]
        y_row[idx[target]+1] = 1
        y_res = where[2]

    if where[0] == "from":
        # c = d from a
        # => c = d + a
        # => c - a = d

        fi = idx[where[3]]
        ti = idx[target]
        dx, dy = where[1], where[2]

        x_row[fi] = -1
        x_row[ti] = 1
        x_res = dx

        y_row[fi+1] = -1
        y_row[ti+1] = 1
        y_res = dy

    if where[0] == "between":
        # fkn = between hallo og x
        # => fx = (xx + bx)//2
        # => 2fx = xx + bx
        # => 2fx - bx = xx
        # => 2fx - bx - xx = 0

        ti = idx[target]
        ai = idx[where[1]]
        bi = idx[where[2]]

        x_row[ti] = 2
        x_row[ai] = -1
        x_row[bi] = -1
        x_res = 0

        y_row[ti+1] = 2
        y_row[ai+1] = -1
        y_row[bi+1] = -1
        y_res = 0

    matrix.append(x_row); sols.append(x_res)
    matrix.append(y_row); sols.append(y_res)

matrix = np.array(matrix)

x, *_ = np.linalg.lstsq(matrix, np.array(sols, dtype=float), rcond=None)

print("Part 2:", f"{round(x[idx['X']])},{round(x[idx['X']+1])}")
