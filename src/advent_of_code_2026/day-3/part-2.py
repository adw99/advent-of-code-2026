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
    print(f"{grid.x()} x {grid.y()}")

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

def find_rotated_squares(grid:Grid, pt:Tuple[int,int]) -> int:
    result = 0
    (x,y) = pt

    # This is brute-force-ish, but runs the 141x141 grid in about .6 seconds
    max_size = grid.x()
    for square_size in range(2,max_size):
        for r in range(1,square_size):
            # take our pt as the left-most corner, the 'rotation' is lumpy due to square matrix
            # imagine rotating the points around the inside of a box
            b = r
            a = square_size - r

            # will it fit?
            if 0 <= (y-a) and y+b < max_size and (x+a+b) < max_size:
                if grid.get( x+b, y-a) == '#' and grid.get( x+a+b, y+b-a) == '#' and grid.get( x+a, y+b) == '#':                    
                    result += 1

    return result

def solve(grid:Grid) -> int:
    result = 0

    for y in range(grid.y()):
        for x in range(grid.x()):
            if grid.get(x,y) == '#':
                result += find_squares(grid,(x,y))
                result += find_rotated_squares(grid,(x,y))

    return result

if __name__ == '__main__':
    print(f"*** Advent of Code 2026, Day 3, Part 2 ***\n")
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

