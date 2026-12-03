import sys
from collections import Counter
from typing import List, Tuple
from aoc_utils.grid import Grid

debug = False

def print_grid(grid:Grid):
    for y in range(grid.y()):
        for x in range(grid.x()):
            print( grid.get(x,y), end="" ) 
        print(' ')
    print(' ')

def find_squares(grid:Grid, pt: Tuple[int,int]) -> int:
    result = 0
    (px,py) = pt

    # only look 'right' and 'down' from starting point
    for x in range(px+1,grid.x()):
        if grid.get(x,py) == '#':
            size = x-px
            if py + size < grid.y():
                if grid.get(px,py+size) == '#' and grid.get(x,py+size) == '#':
                    result += 1
    return result

def solve(grid:Grid) -> int:
    result = 0

    # Naive solution first, but works pretty well on 141x141 grid 
    for y in range(grid.y()):
        for x in range(grid.x()):
            if grid.get(x,y) == '#':
                result += find_squares(grid,(x,y))

    return result

if __name__ == '__main__':
    print(f"*** Advent of Code 2026, Day 3, Part 1 ***\n")
    fname = sys.argv[1] if len(sys.argv) >=2 else 'sample1.txt'
    if len(sys.argv) >=3:
        debug = True

    df = open(fname, "r")
    lines = df.read().splitlines()

    grid = Grid(max_x=len(lines[0]), max_y=len(lines))

    for y in range(len(lines)):
        r = lines[y]
        if len(r.strip())>0:
            for x in range(len(r)):
                grid.set(x,y,r[x])

    if debug:
        print_grid(grid)

    result = solve(grid)

    print(f"Squares: {result}")

