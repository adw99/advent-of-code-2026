import sys, math
from typing import List
import itertools

debug = False


def test(line: str, x: int) -> bool:
    for mask_pos in range(0,x+1):
        chars = set()
        for inc in range(0,math.ceil(len(line)/x)):
            np = (inc * x) + mask_pos
            if np<len(line):
                if line[np] != '?':
                    chars.add(line[np])
                    if len(chars)>1:
                        return False
    return True



def solve(barcode: str) -> int:
    cost = 0
    unique_letters = list({char for char in barcode if char.isalpha() })
    if len(unique_letters) < 2:
        cost = 1
    else:
        for x in range( len(unique_letters), len(barcode)):
            if test(barcode,x):
                cost = x
                break
    if cost == 0:
        cost = len(barcode)
    return cost



if __name__ == '__main__':
    print(f"*** Advent of Code 2026, Day 4, Part 2 ***\n")
    fname = sys.argv[1] if len(sys.argv) >=2 else 'sample1.txt'
    if len(sys.argv) >=3:
        debug = True

    df = open(fname, "r")
    lines = df.read().splitlines()
    barcode = "".join(lines)

    result = solve(barcode)

    print(f"Total cost: {result}")
