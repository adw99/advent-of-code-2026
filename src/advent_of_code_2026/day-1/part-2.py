import sys
from typing import List,Tuple
from functools import lru_cache,cache
import math
from aoc_utils.grid import Grid
from collections import Counter

debug = False

if __name__ == '__main__':
    print(f"*** Advent of Code 2026, Day 1, Part 2 ***\n")
    fname = sys.argv[1] if len(sys.argv) >=2 else 'sample1.txt'
    if len(sys.argv) >=3:
        debug = True

    df = open(fname, "r")
    nums = [int(x) for x in df.read().splitlines()]

    counts = Counter(nums)

    top3 = counts.most_common()[-3:]
    total = 1
    for (num,count) in top3:
        print(f"{num},{count}")
        total *= num

    print(f"Total: {total}")