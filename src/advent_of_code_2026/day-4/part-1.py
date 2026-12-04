import sys, math
from collections import Counter
from typing import List, Tuple
from functools import cache, lru_cache

debug = False
order = "roygbv"

@cache
def repair_complex(line: str) -> Tuple[str,int]:
    # find first damaged position
    idx = line.find("?")
    prev_char = next_char = "x"
    oline = line
    line = line[:idx] + "x" + line[idx+1:]
  
    score = len(line)+1
    best = line


    for c in range(len(order)):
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
            (_,cost) = repair(l)
        else:
            cost = min_repeating_pattern(l)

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
