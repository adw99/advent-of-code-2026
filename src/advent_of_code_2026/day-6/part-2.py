import sys, math
from typing import List, Tuple, Set
from collections import defaultdict
from collections import deque
from functools import cache

debug = False

def run_dijkstra(start: int, nodes: List ,connections: dict) -> dict:

    distances = { }
    for n in nodes:
        distances[n] = math.inf
    distances[start] = 0
    queue  = deque()
    queue.append(start)
    while(len(queue)>0):
        node = queue.popleft()
        dist = distances[node]
        d2 = dist + 1

        for neighbor in connections[node]:
            if d2<distances[neighbor]:
                distances[neighbor]= d2
                queue.append(neighbor)

    return distances

def manhattan_distance( a:Tuple[int,int], b:Tuple[int,int]) -> int:
    (x1,y1) = a
    (x2,y2) = b
    return abs(x1-x2) + abs(y1-y2)

def find_dist( distances: dict, target: int) -> Set[int]:
    result = set()

    for n in distances.keys():
        if distances[n] == target:
            result.add(n)

    return result

@cache
def dist_options( pt: Tuple[int,int], dist: int) -> Set:
    result = set()
    (x,y) = pt
    min_x = 0 if dist>x else x-dist

    for px in range(min_x,x+dist+1):
        dy = dist - abs(x-px)
        result.add( (px,y+dy))
        if y>dy:
            result.add( (px,y-dy) )

    return result

def solve(nodes: List, connections: dict, positions: List) -> Tuple[int,int]:
    result = (-1,-1)

    known = [ n for (n,_) in positions ]
    unknown = [n for n in nodes if n not in known]

    # assuming this is a square/rectangle
    corners = [b for b in nodes if len(list(connections[b]))==2]
    if debug:
        print(f"Corners: {corners}")
    

    dk_maps = {}
    distances = {}
    for n in known:
        dk_maps[n] = run_dijkstra(n,nodes,connections)
        distances[n] = dk_maps[n][target]

    if debug:
        print(f"Target distances: {distances}")

    # Find extra data points
    new_found = []
    for unk in unknown:
        possibles = []
        for (n,(x,y)) in positions:
            possibles.append( dist_options( (x,y), dk_maps[n][unk]))
        common = list(set.intersection(*possibles))
        if len(common) == 1:
            pt = common[0]
            new_found.append( (unk,pt) )
        if len(new_found) > 2: # Only need a couple of exta data points to narrow it down
            break

    if debug:
        print(f"new found points: {new_found}")

    for (nf,(x,y)) in new_found:
        if nf == target:
            return (x,y)
        positions.append( (nf,(x,y)))
        dk_maps[nf] = run_dijkstra(nf,nodes,connections)
        distances[nf] = dk_maps[nf][target]


    possibles = []
    for (n,(x,y)) in positions:
        possibles.append( dist_options( (x,y), dk_maps[n][target]))
    common = list(set.intersection(*possibles))

    if len(common) >= 1:
        return common[0]
    else:
        raise RuntimeError("Did not find any triangulation points")

if __name__ == '__main__':
    print(f"*** Advent of Code 2026, Day 6, Part 2 ***\n")
    fname = sys.argv[1] if len(sys.argv) >=2 else 'sample2.txt'
    if len(sys.argv) >=3:
        debug = True

    df = open(fname, "r")
    lines = df.read().splitlines()

    connections = defaultdict(set)
    nodes = set()
    positions = []
    target = -1

    for l in lines:
        if '-' in l:
            dash = l.find('-')
            first = int(l[:dash])
            clist = [int(x) for x in l[dash+1:].split(',')]
            nodes.add(first)
            for c in clist:
                connections[first].add(c)
                connections[c].add(first)
                nodes.add(c)
        elif ':' in l:
            colon = l.find(':')
            first = int(l[:colon])
            pos = [int(x) for x in l[colon+1:].split(',')]
            positions.append( (first, (pos[0],pos[1])) )
        else:
            if len(l.strip())>0:
                target = int(l)

    if debug:
        print(f"Starting positions: {positions}")
        print(f"Lights: {len(nodes)}")
        print(f"Target: {target}")


    result = solve(list(nodes),connections, positions)

    print(f"Result: {result}")

