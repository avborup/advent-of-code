from sys import stdin
from math import inf
from dataclasses import dataclass

instrs = []
for line in stdin:
    parts = line.split()
    instr = (parts[3], int(parts[4] if parts[3] == '+' else parts[2]))
    cond = (parts[7], int(parts[8])) if len(parts) > 5 else None
    instrs.append((instr, cond))


def run(acc):
    for instr, cond in instrs:
        match cond:
            case ('<', lt) if acc >= lt: continue
            case ('>', gt) if acc <= gt: continue

        match instr:
            case ('+', n): acc += n
            case ('-', n): acc = n - acc

    return acc

print("Part 1:", run(2026))


@dataclass(order=True)
class Interval:
    start: int
    end: int

    def __len__(self):
        return max(0, self.end - self.start + 1)

    def clip(self, lo=-inf, hi=inf):
        return Interval(max(self.start, lo), min(self.end, hi))

    def touches(self, other):
        return self.start <= other.end + 1 and other.start <= self.end + 1

    def merge(self, other):
        return Interval(min(self.start, other.start), max(self.end, other.end))


def merge(intervals):
    merged = []
    for iv in sorted(intervals):
        if merged and merged[-1].touches(iv):
            merged[-1] = merged[-1].merge(iv)
        else:
            merged.append(iv)
    return merged


def backtrack(target):
    intervals = [Interval(target, target)]

    for instr, cond in reversed(instrs):
        new_intervals = []

        for iv in intervals:
            match instr:
                case ('+', n): prev = Interval(iv.start - n, iv.end - n)
                case ('-', n): prev = Interval(n - iv.end, n - iv.start)

            match cond:
                case None:
                    applied, skipped = prev, None
                case ('<', lt):
                    applied, skipped = prev.clip(hi=lt - 1), iv.clip(lo=lt)
                case ('>', gt):
                    applied, skipped = prev.clip(lo=gt + 1), iv.clip(hi=gt)

            new_intervals += filter(None, [applied, skipped])

        intervals = merge(new_intervals)

    return sum(len(iv) for iv in intervals)

print("Part 2:", backtrack(2026))
