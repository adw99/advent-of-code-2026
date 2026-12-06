import sys, math
from typing import List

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



def solve(lines: List[str]) -> int:
    result = 0

    for index,line in enumerate(lines):
        cost = 0
        unique_letters = list({char for char in line if char.isalpha() })
        if len(unique_letters) < 2:
            cost = 1
        else:
            for x in range( len(unique_letters), len(line)):
                if test(line,x):
                    cost = x
                    break
        if cost == 0:
            cost = len(line)
        if debug:
            print(f"{index}) {line} = {cost}")
        result += cost
    return result


if __name__ == '__main__':
    print(f"*** Advent of Code 2026, Day 4, Part 1 Take 2 ***\n")
    fname = sys.argv[1] if len(sys.argv) >=2 else 'sample1.txt'
    if len(sys.argv) >=3:
        debug = True

    df = open(fname, "r")
    lines = df.read().splitlines()

    result = solve(lines)
    print(f"Total cost: {result}")
