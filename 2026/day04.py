from sys import stdin
import sys

sys.setrecursionlimit(100000)

lines = [line.strip() for line in stdin]

# def count(bar, i = 0, instrs = "", pattern = False):
#     print(i, instrs, bar[:i+1])
#
#     if i >= len(bar):
#         return len(instrs)
#
#     if len(instrs) > 0 and (bar[i] == instrs[i % len(instrs)] or bar[i] == "?"):
#         return count(bar, i+1, instrs, True)
#
#     if pattern:
#         return float('inf')
#
#     if bar[i] == "?":
#         return min(count(bar, i+1, instrs + l, pattern) for l in "roygbv")
#
#     return count(bar, i+1, instrs + bar[i], pattern)

def count(s):
    for n in range(1, len(s) + 1):
        pattern = ["?"] * n

        for i, c in enumerate(s):
            if c == "?": continue

            pos = i % n

            if pattern[pos] != "?" and pattern[pos] != c:
                break

            pattern[pos] = c
        else:
            return n

print("Part 1:", sum(count(line) for line in lines))
print("Part 2:", count("".join(lines)))
