import sys, math
from typing import List
from collections import defaultdict
from collections import deque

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

    if debug:
        print(f"Dijkstra({start}) -> {distances}")

    return distances

def solve(nodes: List, connections: dict) -> int:
    result = -1

    # assuming this is a square/rectangle
    corners = [b for b in nodes if len(list(connections[b]))==2]
    if debug:
        print(f"Corners: {corners}")

    dk_maps = []
    for c in corners:
        dk_maps.append( run_dijkstra(c,nodes,connections))

    # "middle" should be equidistant to all corners (?)
    for n in nodes:
        dists = []
        for dkm in dk_maps:
            dists.append( dkm[n])
        if dists[0] == dists[1] == dists[2] == dists[3]:
            print(f">>> Equidistant node: {n}")
            result = n

    return result

if __name__ == '__main__':
    print(f"*** Advent of Code 2026, Day 6, Part 1 ***\n")
    fname = sys.argv[1] if len(sys.argv) >=2 else 'sample1.txt'
    if len(sys.argv) >=3:
        debug = True

    df = open(fname, "r")
    lines = df.read().splitlines()

    connections = defaultdict(set)
    nodes = set()

    for l in lines:
        dash = l.find('-')
        first = int(l[:dash])
        clist = [int(x) for x in l[dash+1:].split(',')]
        nodes.add(first)
        for c in clist:
            connections[first].add(c)
            connections[c].add(first)
            nodes.add(c)

    result = solve(nodes,connections)

    print(f"Result: {result}")


    