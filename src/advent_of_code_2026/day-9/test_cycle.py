import pytest
import part_2
from aoc_utils.grid import Grid

def test_cycle():
    fname = 'solution-1.txt'

    df = open(fname, "r")
    lines = df.read().splitlines()

    grid = Grid(max_x=len(lines[0]), max_y=len(lines))

    part_2.print_grid(grid)

    for y in range(len(lines)):
        r = lines[y]
        if len(r.strip())>0:
            for x in range(len(r)):
                grid.set(x,y,r[x])

    result = part_2.check_for_cycle(grid,(0,0))

    assert result==34

    result2 = part_2.check_for_cycle_2(grid,(0,0))

    assert result2==34
    