import sys, math
from typing import List
import itertools

debug = False

def test(line: str, subset: str) -> bool:
    special = ["ggvr","ggvr","ggvx","ggvo","ggvo","ggvy","ggvy","ggvg","ggvg","ggvb","ggvb","ggvv","ggvv","grvr","rrvr"]

    t = (subset * (math.ceil( len(line)/len(subset) ) ))[:len(line)]

    if debug:
        print(f"*** ({subset}) --> {t}")

    if debug and subset in special:
        print(f"S?>> {t} vs {line}")

    result = True
    for x in range(len(line)):
        if line[x]!= "?" and line[x] != t[x]:
            return False

    return True


def solve(lines: List[str]) -> int:
    result = 0
    barcode_letters = "roygbv"


    for index,line in enumerate(lines):
        cost = 0
        unique_letters = list({char for char in line if char.isalpha() })
        if len(unique_letters) < 2:
            cost = 1
        else:
            for x in range(1,len(line)):
                subset = line[:x]

                if '?' in subset:
                    # hard part :) 
                    matched = False
                    slots = subset.count("?")
                    # for ps in itertools.permutations(barcode_letters,slots):
                    for ps in itertools.product(barcode_letters, repeat=slots):
                        p = list(ps)
                        # build option
                        new_sub = ""
                        idx = 0
                        for sx in range(len(subset)):
                            if subset[sx] == "?":
                                new_sub += p[idx]
                                idx +=1
                            else:
                                new_sub += subset[sx]
                        # print(f"??? {subset} -> {new_sub}")
                        # test option
                        if test(line,new_sub):
                            matched = True
                            break
                    if matched:
                        cost = x
                        break
                else:
                    if test(line,subset):
                        cost = x
                        break
        if cost == 0:
            cost = len(line)
        if debug:
            print(f"{index}) {line} = {cost}")
        result += cost
    return result


if __name__ == '__main__':
    print(f"*** Advent of Code 2026, Day 4, Part 1 Take 2 ***\n")
    fname = sys.argv[1] if len(sys.argv) >=2 else 'sample1.txt'
    if len(sys.argv) >=3:
        debug = True

    df = open(fname, "r")
    lines = df.read().splitlines()

    result = solve(lines)

    print(f"Total cost: {result}")
