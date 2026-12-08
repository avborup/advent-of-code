from sys import stdin

seed = next(stdin).strip().split()[-1]
password_start = int(next(stdin).split()[-1])
password_length = int(next(stdin).split()[-1])

print(seed, password_start, password_length)

s = seed
n = 1
print(s)
while len(s) < password_start + password_length:
    i = n-1
    sub = s[i:i+n]
    print(n, i, i+n, sub)
    s += "".join(reversed(sub))
    n += 1

print("Part 1:", s[password_start-1:password_start+password_length-1])
