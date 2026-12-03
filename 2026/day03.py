from sys import stdin

grid = [line.strip() for line in stdin]
R, C = len(grid), len(grid[0])

def check1(r, c):
    if grid[r][c] != "#":
        return 0

    dist = 1
    squares = 0
    while r + dist < R and c + dist < C:
        candidates = [
            grid[r + dist][c],
            grid[r][c + dist],
            grid[r + dist][c + dist]
        ]

        if all(candidate == "#" for candidate in candidates):
            squares += 1

        dist += 1

    return squares


def check2(r, c):
    if grid[r][c] != "#":
        return 0

    rd = 0
    cd = 0

    squares = 0
    for rd in range(0, max(R, C)):
        for cd in range(1, max(R, C)):
            rr, cc = r + rd, c + cd

            if cc < 0 or cc >= C:
                continue
            if rr < 0 or rr >= R:
                continue

            if grid[rr][cc] != "#":
                continue

            # found 2 corner, verify rest
            la = rd
            lb = cd

            if r+lb>=R or rr+lb >= R:
                continue
            if c-la<0 or cc-la < 0:
                continue

            cand = [
                grid[r + lb][c - la],
                grid[rr + lb][cc - la]
            ]

            if all(candidate == "#" for candidate in cand):
                squares += 1

    return squares


squares = 0
rots = 0
for r in range(0, R):
    for c in range(0, C):
        squares += check1(r, c)
        rots += check2(r, c)

print("Part 1:", squares)
print("Part 2:", rots)
