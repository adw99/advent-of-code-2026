import sys, math
from typing import List, Tuple
from collections import defaultdict
from collections import deque
import re

debug = False

def len_after_loops(seed_length: int, loops: int) -> int:
    if loops == 0:
        return seed_length
    
    return seed_length + math.ceil(((loops*(loops+1))/2))

def solve_loops(seed_length:int, limit: int) -> int:
    # Length will be len(seed) + (n(n+1))2 after n loops (triangular number)
    # use quadratic equation to find n, then round up

    a = 1
    b = 1
    c = -2*(limit-seed_length)

    part = math.sqrt(b**2 - ( 4*a*c ))
    x1 = ( (-1*b) + part )/(2*a)
    x2 = ( (-1*b) - part )/(2*a)

    n = math.ceil(max(x1,x2))

    return n

def solve_letter(seed:str, pos:int) -> str:
    if pos<0:
        raise RuntimeError(f"Invalid character position: {pos}")

    if pos<=len(seed):
        return list(seed)[pos-1]

    # how many iterations to get to this point (or higher)
    n = solve_loops(len(seed), pos)
    len_nmo = len_after_loops(len(seed), n-1)

    delta = (pos-len_nmo)+1

    if delta < 0:
        raise RuntimeError(f"Invalid delta: {delta}")
    # find position of character from last repetition
    if len_nmo < 0:
        raise RuntimeError(f"Invalid previous length: {len_nmo}")

    index = n
    prev_pos = index + (n-delta) + 1

    return solve_letter(seed, prev_pos)


def solve(seed: str, start: int, length: int) -> str:
    result = ""

    # we need letters from start to start+length
    for n in range(start,start+length):
        result += solve_letter(seed,n)

    return result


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

    limit = start + length
    
    print(f"Seed({seed}), start:{start}, length: {length}")

    result = solve(seed,start,length)

    print(f"Password: {result}")

