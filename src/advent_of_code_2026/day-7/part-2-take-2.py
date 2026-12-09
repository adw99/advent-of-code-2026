import sys, math
from typing import List, Tuple
from collections import defaultdict
from collections import deque
import re
import os

# Day 7 Part 2 Solution Try #2 a breadth-first-search-ish  attempt to just solve everything
#
# DOES NOT WORK (on AOC sample data)
# Even with expanding the 'relative' and 'between' rules this does not specific enough data.
# It quickly finds 289 of the 897 locations in my AOC data file.....and then stops finding new ones.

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
    uniques = node_map.keys()
    print(f"Unique nodes: {len(uniques)}, rules: {len(nodes)}")
    complete = False
    KNOWN_POS = {}
    loops = 0

    while not complete:
        prev_known = len(KNOWN_POS.keys())
        for nid in uniques:
            if nid not in KNOWN_POS:
                nl = node_map[nid]
                result = None
                for n in nl:
                    # print(f">> {target} ??? {n}")
                    if n["type"] == "val":
                        result = n["val"]
                        break
                    elif n["type"] == "relative":
                        t2 = n["dep"]
                        if t2 in KNOWN_POS:
                            dp = KNOWN_POS[t2]
                            (px,py) = dp
                            if px>0 and py>0:
                                (x,y) = n["rel"]
                                result = (x+px,y+py)
                                if result[0]<0 or result[1]<0:
                                    raise RuntimeError(f"REL ERROR {n["id"]} {t2} + {dp} = {result}")
                                break
                    elif n["type"] == "between":
                        (a,b) = n["dep"]
                        if a in KNOWN_POS and b in KNOWN_POS:
                            ap = KNOWN_POS[a]
                            bp = KNOWN_POS[b]
                            if ap and bp:
                                (bx,by) = bp
                                (ax,ay) = ap
                                if ax>0 and ay>0 and bx>0 and by>0:
                                    x = math.floor( (ax+bx)/2 )
                                    y = math.floor( (ay+by)/2 )
                                    result = (x,y)
                                    if x<0 or y<0:
                                        raise RuntimeError(f"BETWEEN ERROR {n["id"]} extends ({a},{b}), ({ax},{ay}) -> ({bx},{by}) = ({x},{y})")
                                    break
                    elif n["type"] == "extends":
                        (a,b) = n["dep"]
                        if a in KNOWN_POS and b in KNOWN_POS:
                            ap = KNOWN_POS[a]
                            bp = KNOWN_POS[b]
                            if ap and bp:
                                (ax,ay) = ap
                                (bx,by) = bp
                                x = ax + (ax-bx)
                                y = ay + (ay-by)
                                result = (x,y)
                                if x<0 or y<0:
                                    raise RuntimeError(f"EXTENDS ERROR {n} {ap} -> {bp} = {result}")
                                break
                    else:
                        print(f"BAD NODE?: {n}")
                        if debug and result:
                            print(f"{target} -> {n} = {result}")
                        break
                if result:
                    KNOWN_POS[nid] = result
        if target in KNOWN_POS:
            return KNOWN_POS[target]
        known = len(KNOWN_POS.keys())
        print(f"Loop({loops}), known: {known}")
        if known == prev_known:
            f"We stopped making progress, {known} known. \r\r {KNOWN_POS}"
            examples = 0
            for nid in uniques:
                if nid not in KNOWN_POS:
                    nl = node_map[nid]
                    ds = "Deps: " 
                    for n in nl:
                        deps = n["dep"]
                        ds += f"{deps} "
                    print(f">>> {nid} : {nl} -> {ds}")
                    examples +=1
                    if examples>10:
                        break

            raise RuntimeError(f"We stopped making progress, {known} known. \r\r {KNOWN_POS}")
        else:
            prev_known = known
            loops+=1

if __name__ == '__main__':
    print(f"*** Advent of Code 2026, Day 7, Part 2 - Take 2 ***\n")
    print(os.getcwd())
    fname = sys.argv[1] if len(sys.argv) >=2 else '/Users/wallaker/projects/advent-of-code-2026/src/advent_of_code_2026/day-7/aoc-input1.txt'
    if len(sys.argv) >=3:
        debug = True

    df = open(fname, "r")
    lines = df.read().splitlines()

    loc_rex = re.compile(r"(\D*) is at (\d*),(\d*)")
    rel_rex = re.compile(r"([A-Z]+) is ([-+0-9]+),([-+0-9]+) from ([A-Z]+)")
    between_rex = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")


    nodes = []
    vals = 0
    rels = 0
    between = 0
    extends = 0

    for l in lines:
        if 'at' in l:
            g = loc_rex.search(l)
            if g:
                nodes.append({ "id":g[1], "type":"val", "val": (int(g[2]),int(g[3])) })
                vals += 1
            else:
                print(f"Bad parse?: {l}")
        elif 'from' in l:
            g = rel_rex.search(l)
            if g:
                dx = int(g[2])
                dy = int(g[3])
                nodes.append( {"id": g[1], "type": "relative", "dep": g[4], "rel": (dx,dy)})
                nodes.append( {"id": g[4], "type": "relative", "dep": g[1], "rel": (-1*dx,-1*dy)})
                rels += 2
            else:
                print(f"Bad parse? : {l}")
        elif 'between' in l:
            g = between_rex.search(l)
            if g:
                nodes.append( {"id": g[1], "type": "between", "dep": (g[2],g[3])})
                nodes.append( {"id": g[2], "type": "extends", "dep": (g[1],g[3])})
                nodes.append( {"id": g[3], "type": "extends", "dep": (g[2],g[1])})
                between += 1
                extends += 2


    print(f"Values: {vals}, relatives: {rels}, betweens: {between}, extends: {extends}")

    result = solve(nodes,"X")

    print(f"X is at: {result}")