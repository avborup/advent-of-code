from sys import stdin
import sys
from math import ceil

nxt = lambda: next(stdin).strip().split()[-1]
seed, password_start, password_length = nxt(), int(nxt()) - 1, int(nxt())

def root(pos):
    if pos < len(seed):
        return seed[pos]

    nn = pos - len(seed) + 1
    n = ceil(((8 * nn + 1) ** 0.5 - 1) / 2)
    prev = int(((n - 1) * n) // 2)

    prev = n - 1 + (n - (pos - len(seed) - prev) - 1)

    return root(prev)

def password(pos):
    return "".join(root(pos + i) for i in range(password_length))

print("Part 1:", password(password_start))
print("Part 2:", password(password_start + 100000000000000))
