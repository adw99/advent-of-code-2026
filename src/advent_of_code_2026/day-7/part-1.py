import sys, math
from typing import List, Tuple
from collections import defaultdict
from collections import deque
import re


debug = False

def solve(known_list:List[Tuple], relative:List[Tuple], between:List[Tuple], target:str) -> Tuple[int,int]:
    result = (0,0)
    shovel = [(b,c) for (a,b,c) in between if a == target][0]

    if debug:
        print(f"{target} is between {shovel[0]} and {shovel[1]}")


    complete = False

    known = [pt for (pt,_) in known_list]
    known_map = { pt:(x,y) for (pt,(x,y)) in known_list}

    while not complete:
        prev_found = len(known)

        still_rel = []
        for (pt,(dx,dy),rpt) in relative:
            if rpt in known:
                (rx,ry) = known_map[rpt]
                x = rx + dx
                y = ry + dy
                known.append(pt)
                known_map[pt] = (x,y)
            else:
                still_rel.append((pt,(dx,dy),rpt))
        relative = still_rel

        still_between = []
        for (pt,a,b) in between:
            if a in known and b in known:
                (ax,ay) = known_map[a]
                (bx,by) = known_map[b]
                x = math.floor((ax + bx)/2)
                y = math.floor((ay + by)/2)
                known.append(pt)
                known_map[pt] = (x,y)
            else:
                still_between.append((pt,a,b))
            between = still_between

        if target in known:
            if debug:
                (a,b) = shovel
                # print(f"{a} is at {known_map[a]}")
                # print(f"{b} is at {known_map[b]}")
                for k in known:
                    print(f"{k} is at {known_map[k]}")

            return  known_map[target]

        num_found = len(known)

        if num_found == prev_found:
            print(f"Known: {known}")
            print(f"Relative: {relative}")
            print(f"Between: {between}")
            raise RuntimeError("Did not find any new points in last loop")


    return result

if __name__ == '__main__':
    print(f"*** Advent of Code 2026, Day 7, Part 1 ***\n")
    fname = sys.argv[1] if len(sys.argv) >=2 else 'sample1.txt'
    if len(sys.argv) >=3:
        debug = True

    df = open(fname, "r")
    lines = df.read().splitlines()

    loc_rex = re.compile(r"(\D*) is at (\d*),(\d*)")
    rel_rex = re.compile(r"([A-Z]+) is ([-+0-9]+),([-+0-9]+) from ([A-Z]+)")
    between_rex = re.compile(r"([A-Z]+) is between ([A-Z]+) and ([A-Z]+)")

    known = []
    relative = []
    between = []

    for l in lines:
        if 'at' in l:
            g = loc_rex.search(l)
            if g:
                known.append( (g[1],(int(g[2]),int(g[3]))))
            else:
                print(f"Bad parse?: {l}")
        elif 'from' in l:
            g = rel_rex.search(l)
            if g:
                relative.append( (g[1],(int(g[2]),int(g[3])),g[4] ))
            else:
                print(f"Bad parse? : {l}")
        elif 'between' in l:
            g = between_rex.search(l)
            if g:
                between.append( (g[1],g[2],g[3]))

    if debug:
        print(f"Known: {len(known)}")
        print(f"Relative: {len(relative)}")
        print(f"Between: {len(between)}")
        for (r,(x,y),a) in relative:
            print(f"{r} is ({x},{y}) from {a}")

    shovel = solve(known,relative,between,"SHOVEL")

    print(f"Shovel is at: {shovel}")