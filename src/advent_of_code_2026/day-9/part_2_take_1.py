import sys, math
from typing import List, Tuple
from collections import deque
from aoc_utils.grid import Grid
from itertools import combinations
from functools import cache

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
        "right": False,
        "con": ["up", "down"]
    },
    "-": {
        "up": False,
        "down": False,
        "left": True,
        "right": True,
        "con": ["left", "right"]
    } ,
    "F": {
        "up": False,
        "down": True,
        "left": False,
        "right": True,
        "con": ["down", "right"]

    } ,
    "7": {
        "up": False,
        "down": True,
        "left": True,
        "right": False,
        "con": ["down", "left"]
    },
    "L": {
        "up": True,
        "down": False,
        "left": False,
        "right": True,
        "con": ["up","right"]
    },
    "J": {
        "up": True,
        "down": False,
        "left": True,
        "right": False,
        "con": ["up","left"]
    },
    "#": {
        "up": False,
        "down": False,
        "left": False,
        "right": False,
        "con": []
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

@cache
def find_connection_by_neighbors(nl: Tuple[str,str])-> str:
    for c in connections.keys():
        if connections[c][nl[0]] and connections[c][nl[1]]:
            return c
    raise RuntimeError(f"Could not find connection for {nl}")

@cache
def find_direction(delta: Tuple[int,int]) -> str|None:
    for n in neighbors.keys():
        if neighbors[n]["delta"] == delta:
            return n
    return None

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
        return find_connection_by_neighbors((pos_n[0],pos_n[1]))
    # if more than 2 adjacent non-obstruction squares, see if there are 2 non-damaged ones
    if len(pos_n)>2:
        p2 = []
        for index,n in enumerate(pos_n):
            if ns[index] != '.':
                p2.append(n)
        if len(p2)==2:
            return find_connection_by_neighbors( (p2[0],p2[1]))

    return result

def find_incoming_connections(g2: Grid,x: int,y:int) -> List[str]:
    trace_dir = []
    for nk in neighbors.keys():
        n = neighbors[nk]
        (dx,dy) = n["delta"]
        (nx,ny) = (x+dx,y+dy)
        if 0 <= nx < g2.x() and 0<= ny < g2.y():
            nc = g2.get(nx,ny)
            if nc != "." and nc !='#':
                if connections[nc][n["opp"]]:
                    trace_dir.append(nk)
    return trace_dir

MAGIC_NUMBER = 0
MAX_CYCLE = 0
FIRST_BROKEN = (-1,-1)

def check_for_cycle(grid:Grid, pos:Tuple[int,int]) -> Tuple[int,Tuple[int,int]]:    

    end_characters = ['.','#']
    (x,y) = pos
    val = grid.get(x,y)
    if val in end_characters:
        return (-1,(x,y))

    queue = deque()
    visited = [pos]
    start_dir = connections[val]["con"][0]
    (dx,dy) = neighbors[start_dir]["delta"]
    queue.append( (x+dx,y+dy))
    prev = pos

    while len(queue)>0:
        next = queue.popleft()
        (nx,ny) = next
        if 0 <= nx < grid.x() and 0<= ny < grid.y():
            n_val = grid.get(nx,ny)
            if n_val in end_characters:
                return (-1,prev)
            cons = connections[n_val]["con"]
            for c in cons:
                (dx,dy) = neighbors[c]["delta"]
                (tx,ty) = (nx+dx,ny+dy)
                if (tx,ty) != prev:
                    if (tx,ty) in visited:
                        return (len(visited)+1,prev)
                    else:
                        queue.append( (tx,ty) )
                        visited.append( (nx,ny))
                        prev = (nx,ny)
                        break

    return (-1,prev)

def find_adjacent(grid:Grid, pos:Tuple[int,int], val: str) -> List[str]:
    result = []
    (x,y) = pos
    for n in neighbors.keys():
        (dx,dy) = neighbors[n]["delta"]
        (nx,ny) = (x+dx,y+dy)
        if 0<= nx < grid.x() and 0<= ny < grid.y():
            if grid.get(nx,ny) == val:
                result.append(n)
    return result

def solve_2(grid:Grid) -> Grid:
    g2 = grid.copy()

    (x,y) = g2.first(".")
    if (x,y) == (-1,-1):
        if debug:
            print_grid(g2)
        return g2

    if debug:
        print(f"S2> FBT= ({x},{y}): {grid.get(x,y)}")
    
    # if we didn't solve this in step 1 it has zero or 1 incoming traces
    trace_dir = find_incoming_connections(g2,x,y)
    if debug:
        print(f"S2> ({x},{y}) incoming traces: {trace_dir}")
    if len(trace_dir)>2:
        # This is invalid, return as it
        if debug:
            print(f"Too many incoming connections: {x},{y} : {trace_dir}")
        return g2
    pos_connections = []
    if len(trace_dir) == 1:
        open = find_adjacent(g2,(x,y),".")
        td = trace_dir[0]
        pos_connections = []
        for o in open:
            pos_connections.append( find_connection_by_neighbors( (td,o)))
    elif len(trace_dir) == 2:
        t = find_trace(g2,x,y)
        if t:
            pos_connections.append(t)
    else:
        spots = find_adjacent(g2,(x,y),".")
        cons = list(combinations(spots,2))
        for c in cons:
            (c1,c2) = c
            pos_connections.append( find_connection_by_neighbors( (c1,c2)))

        if(x,y) == FIRST_BROKEN:        
            print(f"S2>> ({x},{y}) -> pc = {pos_connections}")

    for index,pc in enumerate(pos_connections):
        if (x,y) == FIRST_BROKEN:
            print(f"S2> First broken: {index} of {len(pos_connections)}")
        g2.set(x,y,pc)
        # check for a partial circuit - not allowed
        (cycle_len,_) = check_for_cycle(g2,(x,y))
        if cycle_len == MAGIC_NUMBER:
            return g2   
        elif cycle_len == -1:
            g3 = solve_2(g2)
            (cycle_len,_) = check_for_cycle(g3,(x,y))
            if cycle_len == MAGIC_NUMBER:
                return g3

    return g2



def solve_1(grid:Grid) -> Grid:
    g2 = grid.copy()

    completed = False
    while not completed:
        solved = 0
        for y in range(grid.y()):
            for x in range(grid.x()):
                if g2.get(x,y) == '.':
                    t = find_trace(g2,x,y) 

                    if t:
                        g2.set(x,y,t)
                        solved += 1
        if solved == 0:
            completed = True
    return g2


if __name__ == '__main__':
    print(f"*** Advent of Code 2026, Day 9, Part 2 ***\n")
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
        print(f"Grid is {grid.x()} by {grid.y()}")

    MAGIC_NUMBER = ( grid.x() * grid.y() ) - grid.count("#")

    g2 = solve_1(grid)

    if debug:
        print(f"After first solve, grid has {g2.count("#")} obstructions and {g2.count(".")} broken traces left.")

    FIRST_BROKEN = g2.first(".")
    print(f"First broken trace: { FIRST_BROKEN}")
    limit = g2.count(".")
    print(f"Broken traces to fix: {limit}")
    # sys.setrecursionlimit(limit+1)
    g2 = solve_2(g2)
    if g2:
        print_grid(g2)
        result = cost(g2)
        print(f"Cost to print: {result}")