import sys, math
from typing import List, Tuple
from collections import defaultdict
from collections import deque
from aoc_utils.grid import Grid

debug = False

def print_grid(grid:Grid):
    for y in range(grid.y()):
        for x in range(grid.x()):
            print( grid.get(x,y), end="" ) 
        print(' ')
    print(' ')

print_costs = {
    "|": 2 ,
    "-": 3 ,
    "F": 5 ,
    "7": 7 ,
    "L": 11,
    "J": 13,
}

connections = {
    "|": {
        "up": True,
        "down": True,
        "left": False,
        "right": False
    },
    "-": {
        "up": False,
        "down": False,
        "left": True,
        "right": True
    } ,
    "F": {
        "up": False,
        "down": True,
        "left": False,
        "right": True
    } ,
    "7": {
        "up": False,
        "down": True,
        "left": True,
        "right": False
    },
    "L": {
        "up": True,
        "down": False,
        "left": False,
        "right": True
    },
    "J": {
        "up": True,
        "down": False,
        "left": True,
        "right": False
    },
    "#": {
        "up": False,
        "down": False,
        "left": False,
        "right": False
    }

}

neighbors = {
    "up": {
        "delta": (0,-1),
        "opp": "down",
    },
    "down": {
        "delta": (0,1),
        "opp": "up",
    },
    "left": {
        "delta": (-1,0),
        "opp": "right",
    },
    "right": {
        "delta": (1,0),
        "opp": "left",
    }
}

def cost(grid:Grid) -> int:
    total = 0
    for y in range(grid.y()):
        for x in range(grid.x()):
            trace = grid.get(x,y)
            if trace not in ['.','#']:
                px = 1 + y + (x*1000)
                total += print_costs[trace] * px

    return total


def find_connection_by_neighbors(n_list):
    if len(n_list) != 2:
        return None
    else:
        for c in connections.keys():
            if connections[c][n_list[0]] and connections[c][n_list[1]]:
                return c


def find_trace(g2:Grid, x:int, y:int) -> str|None:
    result = None
    ns = []
    pos_n = []
    for n in neighbors.keys():
        (dx,dy) = neighbors[n]["delta"]
        if (0 <= x + dx < g2.x() ) and (0 <= y+dy < g2.y()):
            nt = g2.get(x+dx,y+dy)
            if nt == '.':
                pos_n.append(n)
                ns.append(nt)
            elif connections[nt][neighbors[n]["opp"]]:
                pos_n.append(n)
                ns.append(nt)
    if len(pos_n) == 2:
        # find the connection that matches
        return find_connection_by_neighbors(pos_n)
    # if more than 2 adjacent non-obstructure squares, see if there are 2 non-damaged ones
    if len(pos_n)>2:
        p2 = []
        for index,n in enumerate(pos_n):
            if ns[index] != '.':
                p2.append(n)
        if len(p2)==2:
            return find_connection_by_neighbors(p2)

    return result



def solve(grid:Grid):
    g2 = grid.copy()

    completed = False
    while not completed:
        solved = 0
        for y in range(grid.y()):
            for x in range(grid.x()):
                if g2.get(x,y) == '.':
                    t = find_trace(g2,x,y) 
                    if y==5 and x==1:
                            print(f"({x},{y}) -> {t}")

                    if t:
                        if debug:
                            print(f"({x},{y}) -> {t}")
                        g2.set(x,y,t)
                        solved += 1
        if solved == 0:
            completed = True
        if debug:
            print(f"Solved: {solved}")
    return g2


if __name__ == '__main__':
    print(f"*** Advent of Code 2026, Day 9, Part 1 ***\n")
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

    g2 = solve(grid)

    print_grid(g2)

    result = cost(g2)

    print(f"Cost to print: {result}")