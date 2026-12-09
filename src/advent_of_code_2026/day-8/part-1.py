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
    while len(result)<start+length:
        step += 1
        prefix = result[step-1:(step*2)-1]
        index += step
        if prefix == "":
            raise RuntimeError(f"??? {index}:{step} -> {result}")
        reversed = prefix[::-1]
        result = result + reversed 
        if debug:
            print(f"{step} -> {reversed} : {result}")

    if debug:
        print(f"Final string: {result}")
    return result[start-1:start+length-1]

if __name__ == '__main__':
    print(f"*** Advent of Code 2026, Day 8, Part 1 ***\n")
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

    print(f"Seed({seed}), start:{start}, length: {length}")

    result = solve(seed,start,length)

    print(f"Password: {result}")

# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc
# abcdeacbedccaedebcaecdebcaaccdebcdeaccdebbedeaccdeacbedeaccdceacbedeacc