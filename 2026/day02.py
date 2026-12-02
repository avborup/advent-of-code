from sys import stdin

pattern = "roygbv"
in_program = list(next(stdin).strip())

def part1(program):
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

    return pos


def part2():
    counts = {letter: in_program.count(letter) for letter in pattern}
    order = [pattern[0]] + list(pattern)[::-1][:-1]

    program = ""
    for letter in order:
        program += letter * counts[letter]

    return part1(program)


print("Part 1:", part1(in_program))
print("Part 2:", part2())
