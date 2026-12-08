import sys, math
from typing import List, Tuple
from collections import defaultdict
from collections import deque
import re


debug = False

def get_val(target:str, node_map: dict) -> Tuple[int,int]:
    n = node_map[target]

    if n["type"] == "val":
        return n["val"]
    elif n["type"] == "relative":
        (px,py) = get_val(n["dep"], node_map)
        (x,y) = n["rel"]
        return (x+px,y+py)
    elif n["type"] == "between":
        (a,b) = n["dep"]
        (ax,ay) = get_val(a,node_map)
        (bx,by) = get_val(b,node_map)
        x = math.floor( (ax+bx)/2 )
        y = math.floor( (ay+by)/2 )
        return (x,y)
    else:
        raise RuntimeError(f"Bad node definition ? : {n}")

def solve(nodes: List[dict], target:str) -> Tuple[int,int]:
    result = (0,0)
    node_map = { n["id"]:n for n in nodes}

    return get_val(target, node_map)

    return result

if __name__ == '__main__':
    print(f"*** Advent of Code 2026, Day 7, Part 1 - Take 2 ***\n")
    fname = sys.argv[1] if len(sys.argv) >=2 else 'sample1.txt'
    if len(sys.argv) >=3:
        debug = True

    df = open(fname, "r")
    lines = df.read().splitlines()

    loc_rex = re.compile(r"(\D*) is at (\d*),(\d*)")
    rel_rex = re.compile(r"([A-Z]+) is ([-+0-9]+),([-+0-9]+) from ([A-Z]+)")
    between_rex = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")


    nodes = []

    for l in lines:
        if 'at' in l:
            g = loc_rex.search(l)
            if g:
                nodes.append({ "id":g[1], "type":"val", "val": (int(g[2]),int(g[3])) })
            else:
                print(f"Bad parse?: {l}")
        elif 'from' in l:
            g = rel_rex.search(l)
            if g:
                nodes.append( {"id": g[1], "type": "relative", "dep": g[4], "rel": (int(g[2]),int(g[3]))})
            else:
                print(f"Bad parse? : {l}")
        elif 'between' in l:
            g = between_rex.search(l)
            if g:
                nodes.append( {"id": g[1], "type": "between", "dep": (g[2],g[3])})

    if debug:
        print(f"Nodes: {len(nodes)}")

    shovel = solve(nodes,"SHOVEL")

    print(f"Shovel is at: {shovel}")