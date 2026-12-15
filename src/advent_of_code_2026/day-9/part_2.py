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


def count_broken__traces(g:Grid) -> int:
    total = 0
    for y in range(grid.y()):
        for x in range(grid.x()):
            if grid.get(x,y) == ".":
                total += 1

    return total

def count_obstructions(g:Grid) -> int:
    total = 0
    for y in range(grid.y()):
        for x in range(grid.x()):
            if grid.get(x,y) == "#":
                total += 1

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
    # if more than 2 adjacent non-obstruction squares, see if there are 2 non-damaged ones
    if len(pos_n)>2:
        p2 = []
        for index,n in enumerate(pos_n):
            if ns[index] != '.':
                p2.append(n)
        if len(p2)==2:
            return find_connection_by_neighbors(p2)

    return result

def find_incoming_connections(g2: Grid,x: int,y:int) -> List[str]:
    trace_dir = []
    for nk in neighbors.keys():
        n = neighbors[nk]
        (dx,dy) = n["delta"]
        (nx,ny) = (x+dx,y+dy)
        if 0 <= nx < g2.x() and 0<= ny < grid.y():
            nc = g2.get(nx,ny)
            if nc != "." and nc !='#':
                if connections[nc][n["opp"]]:
                    trace_dir.append(nk)
    return trace_dir

def find_adjacent_obstructions(g2:Grid, x:int, y:int) -> List[str]:
    obs_dir = []
    for nk in neighbors.keys():
        n = neighbors[nk]
        (dx,dy) = n["delta"]
        if 0 <= x+dx < g2.x() and 0<= y+dy < grid.y():
            nc = grid.get(x+dx,y+dy)
            if nc =='#':
                obs_dir.append(nk)
    return obs_dir



def dfs(grid:Grid, pos: Tuple[int,int], prev: Tuple[int,int], visited: List[Tuple[int,int]], dist: int) -> int:
    result = -1
    (x,y) = pos
    val = grid.get(x,y)
    if val != '.' and val != '#':
        c = connections[val]
        for nk in neighbors:
            if c[nk]:
                nb = neighbors[nk]
                (dx,dy) = nb["delta"]
                (nx,ny) = (x+dx,y+dy)
                if 0<= nx < grid.x() and 0<= ny < grid.y() and (nx,ny) != prev and grid.get(nx,ny) != '#':
                    if (nx,ny) in visited:
                        return dist+1
                    else:
                        v2 = visited.copy()
                        v2.append( (nx,ny))
                        return dfs(grid,(nx,ny),pos,v2,dist+1)

    return result

MAGIC_NUMBER = 0
MAX_CYCLE = 0
FIRST_BROKEN = (-1,-1)

def check_for_cycle_2(grid:Grid, pos:Tuple[int,int]) -> int:    

    end_characters = ['.','#']
    (x,y) = pos
    val = grid.get(x,y)
    if val in end_characters:
        return -1

    queue = deque()
    visited = [pos]
    start_dir = connections[val]["con"][0]
    (dx,dy) = neighbors[start_dir]["delta"]
    queue.append( (x+dx,y+dy))
    prev = pos

    while len(queue)>0:
        next = queue.popleft()
        (nx,ny) = next
        n_val = grid.get(nx,ny)
        if n_val in end_characters:
            return -1
        cons = connections[n_val]["con"]
        for c in cons:
            (dx,dy) = neighbors[c]["delta"]
            (tx,ty) = (nx+dx,ny+dy)
            if (tx,ty) != prev:
                if (tx,ty) in visited:
                    return len(visited)+1
                else:
                    queue.append( (tx,ty) )
                    visited.append( (nx,ny))
                    prev = (nx,ny)
                    break

    return -1

def check_for_cycle(grid:Grid, pos:Tuple[int,int]) -> int:    
    global MAX_CYCLE
    visited = [pos]
    cycle_length = dfs(grid, pos, (-1,-1), visited, 0)
    if cycle_length>MAX_CYCLE:
        MAX_CYCLE = cycle_length    

    return cycle_length

def find_first_broken_trace(grid:Grid) -> Tuple[int,int]:
    for y in range(grid.y()):
        for x in range(grid.x()):
            if grid.get(x,y) == '.':
                return (x,y)
    return (-1,-1)

def solve_2(grid:Grid) -> Grid:
    g2 = grid.copy()

    (x,y) = find_first_broken_trace(g2)
    if x==-1 and y==-1:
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
        pos_connections = [k for k in connections.keys() if connections[k][trace_dir[0]] == True and k != '#']
    elif len(trace_dir) == 2:
        t = find_trace(g2,x,y)
        if t:
            pos_connections.append(t)
    else:
        obs_dir = find_adjacent_obstructions(g2,x,y)
        for k in connections.keys():
            if k!= '#':
                con = connections[k]
                good = True
                for od in obs_dir:
                    if con[od]:
                        good = False
                if good:
                    pos_connections.append(k)

        if(x,y) == FIRST_BROKEN:        
            print(f"S2>> ({x},{y}) -> pc = {pos_connections}")

    for index,pc in enumerate(pos_connections):
        if (x,y) == FIRST_BROKEN:
            print(f"S2> First broken: {index} of {len(pos_connections)}")
        g2.set(x,y,pc)
        # check for a partial circuit - not allowed
        cycle_len = check_for_cycle(g2,(x,y))
        if cycle_len == MAGIC_NUMBER:
            return g2
        elif cycle_len == -1: # no cycles
            g3 = solve_2(g2)
            cycle_len = check_for_cycle(g3,(x,y))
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

    MAGIC_NUMBER = ( grid.x() * grid.y() ) - count_obstructions(grid)

    g2 = solve_1(grid)

    if debug:
        print(f"After first solve, grid has {count_obstructions(g2)} obstructions and {count_broken__traces(g2)} broken traces left.")

    FIRST_BROKEN = find_first_broken_trace(g2)
    print(f"First broken trace: { FIRST_BROKEN}")
    g2 = solve_2(g2)
    print_grid(g2)

    result = cost(g2)

    print(f"Cost to print: {result}")