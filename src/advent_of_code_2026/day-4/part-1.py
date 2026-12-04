import sys, math
from collections import Counter
from typing import List, Tuple
from functools import cache, lru_cache

debug = False
order = "roygbv"

def repair_complex(line: str) -> Tuple[str,int]:
    # find first damaged position
    idx = line.find("?")
    prev_char = next_char = "x"
    oline = line
    line = line[:idx] + "x" + line[idx+1:]

    
    # find boundary conditions - what characters are before or after this ?
    if idx == 0:
        prev_char = line.rstrip('?')[-1] # last undamaged character at end of string
    else:
        prev_char = line[idx-1] # previous character in string - we are replacing ?'s in left-to-right fashion
    
    if idx == len(line.rstrip('?')) -1: # are we the last non-? character in string
        next_char = line[0]
    else:
        next_char = next((char for char in line[idx+1:] if char.isalpha()), 'x') # find next alpha char in string


    nc_idx = order.find(next_char)
    pc_idx = order.find(prev_char)

    if nc_idx==-1 or pc_idx==-1:
        print(f"ERROR: {line}({idx}) -> {prev_char} / {next_char}")
        raise RuntimeError(f"Invalid prev/next index: {pc_idx} / {nc_idx}")

    score = len(line)+1
    best = line
    choices = []

    if nc_idx > pc_idx:
        choices = list(range(pc_idx,nc_idx+1))
    else:
        choices = list(range(pc_idx,len(order))) + list(range(0,nc_idx+1))

    print(f"r> {line} - {choices}")


    for c in choices:
        new_line = line[:idx] + order[c] + line[idx+1:]

        if '?' in new_line:
            (final, ns) = repair_complex(new_line)
        else: 
            final = new_line
            ns = min_repeating_pattern(final)

        if ns< score:
            score = ns
            best = final

    
    return (best,score)

def repair(line: str) -> Tuple[str,int]:

    size = len(line)
    unique_letters = list({char for char in line if char.isalpha() })
    uniques = len(unique_letters)

    # Handle the easy cases
    if uniques == 0:
        return ( line.replace("?", order[0]), 1)
    elif uniques == 1:
        return ( line.replace("?", unique_letters[0]) ,1)

    # At least two unique letters and at least one damaged character
    return repair_complex(line)


def min_repeating_pattern(line: str) -> int:

    line_length = len(line)

    for x in range(1,line_length):
        subset = (line[:x] * (math.ceil(line_length/x)))[:line_length]
        if subset == line:
            return x

    return line_length


def solve(lines: List[str]) -> int:
    result = 0

    for index,l in enumerate(lines):
        nl = l
        if '?' in l:
            (nl,cost) = repair(l)
            if cost > len(l):
                print(f"ERROR: {l} -> {cost}")
            # elif cost == len(l):
            #     print(f"*** {l} -> {nl} ({cost}) ??")
        else:
            cost = min_repeating_pattern(l)

        print(f"({index+1}){l} -> {cost}")
        result += cost

    return result


if __name__ == '__main__':
    print(f"*** Advent of Code 2026, Day 4, Part 1 ***\n")
    fname = sys.argv[1] if len(sys.argv) >=2 else 'sample1.txt'
    if len(sys.argv) >=3:
        debug = True

    df = open(fname, "r")
    lines = df.read().splitlines()

    result = solve(lines)

    print(f"Total cost: {result}")
