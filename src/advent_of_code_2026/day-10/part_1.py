import sys, math
from typing import List, Tuple
from collections import defaultdict
from collections import deque, defaultdict
from aoc_utils.grid import Grid

debug = False

directions = {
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

def build_grid(lines: List[str]) -> Grid:
    grid = Grid(max_x=len(lines[0]), max_y=len(lines))

    for y in range(len(lines)):
        r = lines[y]
        if len(r.strip())>0:
            for x in range(len(r)):
                grid.set(x,y,r[x])
    return grid


def run_dijkstra(grid:Grid, start:Tuple[int,int]) -> dict:

    distances = defaultdict(lambda: math.inf)
    distances[start] = 0
    queue  = deque()
    queue.append(start)
    while(len(queue)>0):
        node = queue.popleft()
        dist = distances[node]
        d2 = dist + 1
        (x,y) = node
        for dir in directions.keys():
            (dx,dy) = directions[dir]["delta"]
            (nx,ny) = (x+dx,y+dy)
            if 0 <= nx < grid.x() and 0<= y <grid.y():
                neighbor = (nx,ny)
                val = grid.get(nx,ny)
                if val != '#':
                    if d2<distances[neighbor]:
                        distances[neighbor]= d2
                        queue.append(neighbor)

    if debug:
        print(f"Dijkstra({start}) -> {distances}")

    return distances

def manhattan_distances(p1:Tuple[int,int],p2:Tuple[int,int]) -> int:
    return abs(p1[0]-p2[0]) + abs(p1[1]-p2[1])

def solve_grid(grid:Grid) -> int:
    if debug:
        grid.print()
    
    robots = grid.find('@')
    shelters = grid.find('S')

    options = []
    for r in robots:
        opts = []
        distances = run_dijkstra(grid,r)
        for index,s in enumerate(shelters):
            if distances[s] != math.inf:
                opts.append((index,distances[s]))
        options.append(opts)
    if debug:
        print(f"Robot-shelter options: {robots} - {options}")


    result = 0
    for o in options:
        if len(o) == 1:
            (s_num,dist) = o[0]
            result += dist
        else:
            raise RuntimeError(f"Robot can reach two shelters: {options}")

    return result

if __name__ == '__main__':
    print(f"*** Advent of Code 2026, Day 9, Part 1 ***\n")
    fname = sys.argv[1] if len(sys.argv) >=2 else 'sample1.txt'
    if len(sys.argv) >=3:
        debug = True

    df = open(fname, "r")
    lines = df.read().splitlines()

    sections = []
    curr_section = []
    for l in lines:
        if len(l.strip())>0:
            curr_section.append(l)
        else:
            sections.append(curr_section)
            curr_section=[]
    if len(curr_section)>0:
        sections.append(curr_section)

    grids=[build_grid(s) for s in sections]
    results =[solve_grid(g) for g in grids]
    print(f"Grid results: {results} = {math.prod(results)}")


