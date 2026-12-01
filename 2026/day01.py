from sys import stdin
from math import prod
from collections import defaultdict

nums = [int(line) for line in stdin]

counts = defaultdict(int)
for num in nums:
    counts[num] += 1

common = sorted(counts, key=lambda n: counts[n], reverse=True)

print("Part 1:", prod(common[:3]))
print("Part 2:", prod(common[-3:]))
