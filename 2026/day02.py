from sys import stdin

pattern = "roygbv"
program = list(next(stdin).strip())

# { r: 0, o: 1, y: 2, ... }
offset = {pattern[i]: i for i in range(len(pattern))}

pos = 0

for waypoint in program:
    prev = pos
    cur = pattern[pos % 6]

    if cur == waypoint:
        pos += 6
    else:
        pos += offset[waypoint] - (pos%6)
        if pos <= prev:
            pos += 6


print(pos)
