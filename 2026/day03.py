from sys import stdin
from collections import defaultdict

trees = defaultdict(lambda: ".", {
    (r, c): "#"
    for r, line in enumerate(stdin)
    for c, ch in enumerate(line)
    if ch == "#"
})
R, C = max(r for r, _ in trees) + 1, max(c for _, c in trees) + 1

part1, part2 = 0, 0

def check(r, c):
    global part1, part2

    for rd in range(0, R):
        for cd in range(1, C):
            rr, cc = r + rd, c + cd

            if trees[(rr, cc)] != "#":
                continue

            if (trees[(r + cd, c - rd)], trees[(rr + cd, cc - rd)]) == ("#", "#"):
                part1 += 1 if rd == 0 else 0
                part2 += 1


for tree in list(trees):
    check(*tree)

print("Part 1:", part1)
print("Part 2:", part2)
