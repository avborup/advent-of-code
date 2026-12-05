from sys import stdin
from itertools import product
from collections import deque

buttons = []
for s in next(stdin).split():
    s = s.strip("[]")
    if s.startswith("*"): buttons.append(("*", int(s[1:])))
    elif s.startswith("/"): buttons.append(("/", int(s[1:])))
    elif "->" in s: buttons.append(("->", int(s.split("->")[0]), int(s.split("->")[1])))
    elif s == "bksp" or s == "oct": buttons.append((s,))
    else: buttons.append(("", int(s)))


def apply(btn, display):
    op, *args = btn
    match op:
        case "": return 10*display + args[0]
        case "*": return display * args[0]
        case "/": return display // args[0]
        case "->": return int(str(display).replace(str(args[0]), str(args[1])))
        case "oct": return int(f"{int(display):o}")
        case "bksp": return display // 10


def bfs(limit):
    seen = set()
    queue = deque([(0, b, 1) for b in buttons])

    while queue:
        display, btn, depth = queue.popleft()

        seen.add(int(display))

        if depth > limit: continue

        for b in buttons:
            new_display = apply(btn, display)
            if new_display > 9999: continue
            if new_display in seen: continue
            queue.append((new_display, b, depth+1))

    return sum(seen)

print("Part 1:", bfs(3))
print("Part 2:", bfs(float('inf')))
