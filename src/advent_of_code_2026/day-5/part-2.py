import sys, math
import re
from typing import List
from collections import deque

debug = False

def display_to_num(display: str) -> int:
    if len(display) == 0:
        return 0
    else:
        return int(display)

def num_to_display(num: int) -> str:
    if num == 0:
        return ""
    else:
        return str(num)

def find_button(raw:str) -> dict:
    for b in buttons:
        if b["raw"] == raw:
            return b
    raise RuntimeError(f"Could not find button: {raw}")

def solve(buttons: List[dict], max_length: int) -> int:
    result = 0
    values = set()
    explored = set()
    values.add(0)
    explored.add(0)
    queue = deque()
    for btn in [ b for b in buttons if b["on_zero"]]:
        queue.append( ("0", btn) )

    while len(queue)>0:
        (display,btn) = queue.popleft()
        d2 = press_button(btn,display)
        v2 = display_to_num(d2)
        if v2 not in explored:
            explored.add(v2)
            if len(d2)<=max_length:
                values.add(v2)
                for b in buttons:
                    queue.append( (d2,b) )

    if debug:
        print(f"Values: {list(values)}")    
    result = sum(list(values))
    return result



def press_button(button: dict, display:str) -> str:

    bt = button["type"]

    match bt:
        case "number":
            if display == "0":
                n = button["value"]
            else:
                if len(display)<4:
                    n = display + button["value"] 
                else:
                    n = display
            # if debug:
            #     print(f"number: {display} to {n}")
            return n
        case "math":
            dval = display_to_num(display)
            if dval == 0:
                return "0"
            op = button["operation"]
            val = int(button["value"])
            if op == "*":
                n = dval * val
                # if debug:
                #     print(f"{dval} * {val} == {n}")
                if len(str(n))<=4:
                    return num_to_display(n)
                else:
                    return display
            elif op == '/':
                return num_to_display( math.floor( dval/val) )
            else:
                print(f"ERROR: unkown math operand: {op}")
        case "swap":
            return display.replace( button["from"], button["to"])
        case "convert":
            if display == "0":
                return display
            else:
                d2 = f"{display_to_num(display):o}"
                if len(d2) <= 4:
                    return d2
                else:
                    return display
        case "edit":
            if button["value"] == "bksp":
                if len(display)>1:
                    return display[:-1]
                else:
                    return "0"
            else:
                print(f"ERROR: unknown edit({button})")

    return display


if __name__ == '__main__':
    print(f"*** Advent of Code 2026, Day 6, Part 2 ***\n")
    fname = sys.argv[1] if len(sys.argv) >=2 else 'sample1.txt'
    if len(sys.argv) >=3:
        debug = True

    df = open(fname, "r")
    lines = df.read().splitlines()

    _rex = re.compile(r"\[(\S*)\]")
    buttons = [ ]
    for b in lines[0].split(" "):
        g = _rex.search(b)
        if g is None or g[1] is None or len(g[1]) == 0:
            raise ValueError(f"Bad file input: {b}")
        text = g[1]
        if len(text) == 1: 
            buttons.append( { "type": "number", "value": text, "raw": text, "on_zero": True})
        elif text[0] in "*/":
            buttons.append( { "type": "math", "operation": text[0], "value": text[1], "raw": text, "on_zero": False})
        elif '->' in text:
            buttons.append( { "type": "swap", "from": text[0], "to": text[3], "raw": text, "on_zero": True})
        elif text == 'oct':
            buttons.append( { "type": "convert", "value": text, "raw": text, "on_zero": False})
        elif text == 'bksp':
            buttons.append( { "type" : "edit", "value": text, "raw": text, "on_zero": False})
        else:
            raise ValueError(f"Bad file input: {b}")

    if debug:
        print(buttons)

    result = solve(buttons,4)

    print(f"Total: {result}")