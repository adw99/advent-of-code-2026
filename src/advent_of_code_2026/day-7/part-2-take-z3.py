import sys, math
from typing import List, Tuple, Set
from collections import defaultdict
from collections import deque
import re
from z3 import Real, Solver, sat

# Day 7 Part 2 using Z3.
# Works, runs quickly, does not inspire any pride whatsover

debug = False



def solve(nodes: List[dict], pts:Set, target:str) -> Tuple[int,int]|None:
    global MAX_DEPTH
    global debug
    point_list = list(pts)

    node_map = defaultdict(list)
    for n in nodes:
        node_map[n["id"]].append(n)
    uniques = node_map.keys()
    points = {}
    for i in point_list:
        points[i] = ( (Real(f'x_{i}'), Real(f'y_{i}')) )
    s = Solver()
    for nid in uniques:
        (ptx,pty) = points[nid]
        nl = node_map[nid]
        for n in nl:
            if n["type"] == "val":
                (x,y) = n["val"]
                s.add(ptx == x)
                s.add(pty == y)
            elif n["type"]=="relative":
                dep_ip = n["dep"]
                (dptx,dpty) = points[dep_ip]
                (x,y) = n["rel"]
                s.add(dptx + x == ptx)
                s.add(dpty + y == pty)
            elif n["type"] == "between":
                (a,b) = n["dep"]
                (aptx,apty) = points[a]
                (bptx,bpty) = points[b]
                s.add(ptx == (aptx+bptx)/2)
                s.add(pty == (apty+bpty)/2)
    cr = s.check()
    if cr == sat:
        m = s.model()
        target_points = points[target]
        tx = m.eval(target_points[0]).as_long()
        ty = m.eval(target_points[1]).as_long()
        print( (tx,ty) )
        return (tx,ty)




if __name__ == '__main__':
    print(f"*** Advent of Code 2026, Day 7, Part 2 ***\n")
    fname = sys.argv[1] if len(sys.argv) >=2 else 'sample1.txt'
    if len(sys.argv) >=3:
        debug = True

    df = open(fname, "r")
    lines = df.read().splitlines()

    loc_rex = re.compile(r"(\D*) is at (\d*),(\d*)")
    rel_rex = re.compile(r"([A-Z]+) is ([-+0-9]+),([-+0-9]+) from ([A-Z]+)")
    between_rex = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")


    nodes = []
    pts = set()

    for l in lines:
        if 'at' in l:
            g = loc_rex.search(l)
            if g:
                nodes.append({ "id":g[1], "type":"val", "val": (int(g[2]),int(g[3])) })
                pts.add(g[1])
            else:
                print(f"Bad parse?: {l}")
        elif 'from' in l:
            g = rel_rex.search(l)
            if g:
                dx = int(g[2])
                dy = int(g[3])
                nodes.append( {"id": g[1], "type": "relative", "dep": g[4], "rel": (dx,dy)})
                pts.add(g[1])
                pts.add(g[4])


            else:
                print(f"Bad parse? : {l}")
        elif 'between' in l:
            g = between_rex.search(l)
            if g:
                nodes.append( {"id": g[1], "type": "between", "dep": (g[2],g[3])})
                pts.add(g[1])
                pts.add(g[2])
                pts.add(g[3])


            else:
                print(f"Bad parse? : {l}")

    result = solve(nodes,pts,"X")

    print(f"X is at: {result}")