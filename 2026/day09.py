from sys import stdin

grid = {
    (r, c): set("|-F7LJ") if ch == "." else {ch}
    for r, line in enumerate(stdin)
    for c, ch in enumerate(line.strip())
}
R, C = max(r for r, _ in grid) + 1, max(c for _, c in grid) + 1

dirs = [(0, 1), (1, 0), (0, -1), (-1, 0)]
RIGHT, BELOW, LEFT, ABOVE = dirs

def try_place(r, c):
    options = grid[(r, c)]
    determined = []
    for dr, dc in dirs:
        nr, nc = r+dr, c+dc

        if nr < 0 or nr >= R or nc < 0 or nc >= C:
            determined.append(((dr, dc), "#"))
        elif len(grid[(nr, nc)]) == 1:
            determined.append(((dr, dc), next(iter(grid[(nr, nc)]))))

    if len(determined) < 2:
        return False

    before = len(options)
    for dir, ch in determined:
        if dir == LEFT and ch not in "LF-": options -= set("J7-")
        if dir == RIGHT and ch not in "J7-": options -= set("LF-")
        if dir == ABOVE and ch not in "7F|": options -= set("J|L")
        if dir == BELOW and ch not in "J|L": options -= set("7F|")

        if dir == LEFT and ch in "FL-": options -= set("FL|")
        if dir == RIGHT and ch in "J7-": options -= set("J7|")
        if dir == ABOVE and ch in "7F|": options -= set("7F-")
        if dir == BELOW and ch in "J|L": options -= set("JL-")

    return len(options) != before


# opt to make, add queue and put adj into it on modifications
modified = True
while modified:
    modified = False
    for r in range(R):
        for c in range(C):
            if len(grid[(r, c)]) > 1:
                if try_place(r, c):
                    modified = True

part1 = 0
bases = {"|": 2, "-": 3, "F": 5, "7": 7, "L": 11, "J": 13}
for r in range(R):
    for c in range(C):
        opts = grid[(r, c)]
        if len(opts) == 1:
            ch = next(iter(opts))
            if ch in bases:
                part1 += bases[ch] * (1 + r + 1000 * c)

print(grid)

print("Part 1:", part1)
