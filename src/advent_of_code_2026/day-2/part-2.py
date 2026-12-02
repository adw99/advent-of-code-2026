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

def sort_program(waypoints: str, program: List[str]) -> List[str]:
    sp = []
    values = {}
    for index, w in enumerate(list(waypoints)):
        values[w] = index
    values['r'] = len(waypoints)

    sp = sorted(program, key=lambda u:values[u], reverse=True)
    return sp

if __name__ == '__main__':
    print(f"*** Advent of Code 2026, Day 2, Part 2 ***\n")
    fname = sys.argv[1] if len(sys.argv) >=2 else 'sample2.txt'
    if len(sys.argv) >=3:
        debug = True

    df = open(fname, "r")
    program = list(df.read().strip())

    waypoints = "roygbv"

    program = sort_program(waypoints,program)

    result = solve(waypoints,program)

    print(f"Result: {result}")
