import sys, math
from typing import List, Tuple
from collections import defaultdict
from collections import deque
import re

# Day 7 Part 2 Solution attempt as a depth-first-search of the dependency tree
#
# Does not complete! (In any reasonable time) Grinds to a halt trying to work through suspiciously
# long dependency chains


debug = False

MAX_DEPTH = 0
KNOWN_POS = {}

def get_val(target:str, node_map: dict, depth:int, visited:List ) -> Tuple[int,int]|None:
    global debug
    nl = node_map[target]
    if debug:
        print(f"get_val({target}), {depth} : {nl}")
    if target in KNOWN_POS.keys():
        return KNOWN_POS[target]
    
    if depth>MAX_DEPTH:
        return None
    
    # print(f"{target} === {nl}")

    result = None

    for n in nl:
        # print(f">> {target} ??? {n}")
        if n["type"] == "val":
            result = n["val"]
        elif n["type"] == "relative":
            t2 = n["dep"]
            if t2 not in visited:
                nv = visited.copy()
                nv.append(target)
                dp = get_val(t2, node_map, depth+1, nv)
                if dp:
                    (px,py) = dp
                    if px>0 and py>0:
                        (x,y) = n["rel"]
                        result = (x+px,y+py)
                        if result[0]<0 or result[1]<0:
                            raise RuntimeError(f"REL ERROR {n["id"]} {t2} + {dp} = {result}")
        elif n["type"] == "between":
            (a,b) = n["dep"]
            if a not in visited and b not in visited:
                nv = visited.copy()
                nv.append(target)
                ap = get_val(a,node_map, depth+1, nv)
                bp = get_val(b,node_map, depth+1, nv)
                if ap and bp:
                    (bx,by) = bp
                    (ax,ay) = ap
                    if ax>0 and ay>0 and bx>0 and by>0:
                        x = math.floor( (ax+bx)/2 )
                        y = math.floor( (ay+by)/2 )
                        result = (x,y)
                        if x<0 or y<0:
                            raise RuntimeError(f"BETWEEN ERROR {n["id"]} extends ({a},{b}), ({ax},{ay}) -> ({bx},{by}) = ({x},{y})")
        elif n["type"] == "extends":
            (a,b) = n["dep"]
            if a not in visited and b not in visited:
                nv = visited.copy()
                nv.append(target)
                ap = get_val(a,node_map, depth+1, nv)
                bp = get_val(b,node_map, depth+1, nv)
                if ap and bp:
                    (ax,ay) = ap
                    (bx,by) = bp
                    x = ax + (ax-bx)
                    y = ay + (ay-by)
                    result = (x,y)
                    if x<0 or y<0:
                        raise RuntimeError(f"EXTENDS ERROR {n} {ap} -> {bp} = {result}")
                    if debug:
                        print(f"{n["id"]} extends ({a},{b}), ({ax},{ay}) -> ({bx},{by}) = ({x},{y})")
        else:
            print(f"BAD NODE?: {n}")
            if debug and result:
                print(f"{target} -> {n} = {result}")
            break

    if result:
        KNOWN_POS[target] = result
        if debug:
            print(f"{target} at {result} --- {len(KNOWN_POS.keys())}")
    return result

def solve(nodes: List[dict], target:str) -> Tuple[int,int]|None:
    global MAX_DEPTH
    global debug

    node_map = defaultdict(list)
    for n in nodes:
        node_map[n["id"]].append(n)
    points = len(node_map.keys())

    result = None    
    if debug:
        print(f"Points: {points}, rules: {len(nodes)}")

    max_values = [10,20,40,120,200]
    index = 0
    while result == None:
        MAX_DEPTH = max_values[index]
        print(f"**** RUN {MAX_DEPTH} **** ... {len(KNOWN_POS.keys())}")
        result = get_val(target, node_map, 1, [])
        index += 1
        # if MAX_DEPTH>40:
        #     debug = True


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
                dx = int(g[2])
                dy = int(g[3])
                nodes.append( {"id": g[1], "type": "relative", "dep": g[4], "rel": (dx,dy)})
                nodes.append( {"id": g[4], "type": "relative", "dep": g[1], "rel": (-1*dx,-1*dy)})
            else:
                print(f"Bad parse? : {l}")
        elif 'between' in l:
            g = between_rex.search(l)
            if g:
                nodes.append( {"id": g[1], "type": "between", "dep": (g[2],g[3])})
                nodes.append( {"id": g[2], "type": "extends", "dep": (g[1],g[3])})
                nodes.append( {"id": g[3], "type": "extends", "dep": (g[2],g[1])})
            else:
                print(f"Bad parse? : {l}")

    result = solve(nodes,"X")

    print(f"X is at: {result}")