import sys
from collections import Counter
from typing import List

debug = False


def solve(waypoints: str, program: List[str] ) -> int:
    result = 0

    pos = 0 # start at first 'r'

    for p in program:
        np = waypoints.find(p)
        if np > pos:
            result += (np-pos)
        else:
            result += ( (len(waypoints)-pos) + np )
        pos = np

    return result

if __name__ == '__main__':
    print(f"*** Advent of Code 2026, Day 2, Part 1 ***\n")
    fname = sys.argv[1] if len(sys.argv) >=2 else 'sample1.txt'
    if len(sys.argv) >=3:
        debug = True

    df = open(fname, "r")
    program = list(df.read().strip())

    waypoints = "roygbv"

    result = solve(waypoints,program)

    print(f"Result: {result}")
