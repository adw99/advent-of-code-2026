import sys, math
from typing import List, Tuple
from collections import deque, defaultdict
from aoc_utils.grid import Grid

debug = False

directions = [ (0,-1),(0,1),(-1,0),(1,0) ]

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

def check_solution(grid:Grid, robots:List[Tuple[int,int]]) -> bool:
    for (rx,ry) in robots:
        if grid.get(rx,ry) != 'S':
            return False
    return True

def robot_state(robots: List[Tuple[int,int]]) -> Tuple:
    pos = []
    for (rx,ry) in robots:
        pos.append(rx)
        pos.append(ry)
    return tuple(pos)

def solve_grid_tree(grid:Grid, robots:List[Tuple[int,int]], back:str, path:List[str], visited:List[Tuple]) -> int:
    if check_solution(grid,robots):
        return len(path)
    best_path = math.inf
    g2 = grid.copy()
    for nk in neighbors.keys():
        if nk != back:
            # Can at least one robot move this direction?
            (dx,dy) = neighbors[nk]["delta"]
            move = False
            for (rx,ry) in robots:
                if grid.get(rx+dx,ry+dy) in [".","S"]:
                    move = True
                    break
            if move:
                new_bots = []
                for (rx,ry) in robots:
                    if grid.get(rx+dx,ry+dy) in [".","S"]:
                        new_bots.append((rx+dx,ry+dy))
                    else:
                        new_bots.append( (rx,ry))
                new_state = robot_state(new_bots)
                if new_state not in visited:
                    new_visited = visited.copy()
                    new_visited.append(new_state)
                    new_path = path.copy()
                    new_path.append(nk)

                    # if debug:
                    #     print(f">>> {nk} -> {new_bots}")
                    pl = solve_grid_tree(g2, new_bots, neighbors[nk]["opp"], new_path, new_visited )
                    if pl < best_path and pl != -1:
                        best_path = pl

    result = best_path if best_path != math.inf else -1 
    return int(result)


def solve_grid(grid:Grid) -> int:
    if debug:
        grid.print()
    
    robots = grid.find('@')


    visited = [ robot_state(robots) ]
    print(f"Starting state: {visited[0]}")
    moves = solve_grid_tree(grid, robots, "", [], visited)
    if debug:
        print(f"Grid solution: {moves}")
    return moves

if __name__ == '__main__':
    print(f"*** Advent of Code 2026, Day 10, Part 2 ***\n")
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

    grids=[Grid.from_lines(s) for s in sections]
    results =[solve_grid(g) for g in grids]
    print(f"Grid results: {results} = {math.prod(results)}")
