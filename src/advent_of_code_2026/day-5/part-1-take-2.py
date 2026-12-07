import sys, math
import re
from typing import List, Set
import itertools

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


def dfs( display: str, depth: int, max_depth: int, button: dict) -> Set[int]:
    result = set()

    # Press the button!
    d2 = press_button(button,display)

    if max_depth>depth:
        # Push more buttons!
        for b in buttons:
            rb = dfs( d2, depth+1, max_depth, b)
            result = result | rb
    else:
        result.add(display_to_num(d2))

    return result


def solve(buttons: List[dict], presses: int) -> int:
    result = 0
    values = set()

    first_buttons = [ b for b in buttons if b["on_zero"]]
    display = "0"
    for max_depth in range(1,presses+1):
        for b in first_buttons:
            rb = dfs(display,1,max_depth,b)
            values = values | rb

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
                n = display + button["value"] 
            return n
        case "math":
            dval = display_to_num(display)
            if dval == 0:
                return "0"
            op = button["operation"]
            val = int(button["value"])
            if op == "*":
                n = dval * val
                return num_to_display(n)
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
                return f"{display_to_num(display):o}"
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
    print(f"*** Advent of Code 2026, Day 5, Part 1 - Take 2 ***\n")
    fname = sys.argv[1] if len(sys.argv) >=2 else 'sample1.txt'
    if len(sys.argv) >=3:
        debug = True

    df = open(fname, "r")
    lines = df.read().splitlines()

    buttons = []
    _rex = re.compile(r"\[(\S*)\]")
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
            print(f"Parsing error: {text}")

    if debug:
        print(buttons)

    result = solve(buttons,3)

    print(f"Total: {result}")