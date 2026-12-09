import sys, math
from typing import List, Tuple
from collections import defaultdict
from collections import deque
import re

debug = False

def solve(seed: str, start: int, length: int) -> str:
    result = ""

    result = seed
    step = 0
    index = 0
    offset = 0

    while (len(result)+offset)<start+length:
        if step % 100 == 0:
            print(f"Step {step}, offset({offset}) - length({len(result)}): {len(result)+offset}")
        step += 1
        p_start = 0
        p_end = p_start + step
        prefix = result[p_start:p_end]
        index += step
        if prefix == "":
            raise RuntimeError(f"??? {index}:{step} -> {result}")
        reversed = prefix[::-1]
        # after each step, remove the first letter
        result = (result + reversed)[1:]
        offset += 1

        if debug:
            print(f"{step} -> {reversed} : {result} ({offset})")

    if debug:
        print(f"Final string: {result}")

    fstart = (start-1)-offset
    fend = (start+length-1)-offset
    return result[fstart:fend]

if __name__ == '__main__':
    print(f"*** Advent of Code 2026, Day 8, Part 2 ***\n")
    fname = sys.argv[1] if len(sys.argv) >=2 else 'sample1.txt'
    if len(sys.argv) >=3:
        debug = True

    df = open(fname, "r")
    lines = df.read().splitlines()

    seed = ""
    start = length = 0

    for l in lines:
        if 'Seed' in l:
            c = l.index(':')
            seed = l[c+1:].strip()
        elif 'start' in l:
            c = l.index(':')
            start = int( l[c+1:].strip() )
        elif 'length' in l:
            c = l.index(':')
            length = int( l[c+1:].strip() )

    start += 100000000000000

    print(f"Seed({seed}), start:{start}, length: {length}")

    result = solve(seed,start,length)

    print(f"Password: {result}")

# 100000000000000
#        60505508