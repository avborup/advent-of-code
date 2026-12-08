from sys import stdin
import sys
from math import ceil, isqrt

inp = lambda: next(stdin).strip().split()[-1]
seed, password_start, password_length = inp(), int(inp()) - 1, int(inp())

def letter_at(pos):
    if pos < len(seed):
        return seed[pos]

    past_seed = pos - len(seed)
    block_size = (isqrt(8 * (past_seed + 1)) + 1) // 2
    block_start = block_size * (block_size - 1) // 2
    into_block = past_seed - block_start
    source = 2 * (block_size - 1) - into_block

    return letter_at(source)

def password(pos):
    return "".join(letter_at(pos + i) for i in range(password_length))

print("Part 1:", password(password_start))
print("Part 2:", password(password_start + 100000000000000))
