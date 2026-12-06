import sys, math
import re
from typing import List, Tuple, NamedTuple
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

def solve(buttons: List[dict], presses: int) -> int:
    result = 0
    values = set()
    for length in range(1,presses+1):
        for button_list in itertools.product(buttons, repeat=length):
            display = "0"
            # if the first button push isn't a number, we're just replicating a shorter sequence
            for b in button_list:
                d2 = press_button(b,display)
                # if debug:
                #     print(f"({display}) -> ({d2}) ({b})")
                display = d2
            val = display_to_num(display)
            if debug and val!=0:
                print("------")
                print(f"({display}):{val} --> {[b["raw"] for b in button_list]}")
            if val != 0:
                values.add(val)
            display = ""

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
    print(f"*** Advent of Code 2026, Day 4, Part 1 Take 2 ***\n")
    fname = sys.argv[1] if len(sys.argv) >=2 else 'sample1.txt'
    if len(sys.argv) >=3:
        debug = True

    df = open(fname, "r")
    lines = df.read().splitlines()

    _rex = re.compile(r"\[(\S*)\]")
    buttons = [ ]
    for b in lines[0].split(" "):
        g = _rex.search(b)
        text = g[1]
        if len(text) == 1: 
            buttons.append( { "type": "number", "value": text, "raw": text})
        elif text[0] in "*/":
            buttons.append( { "type": "math", "operation": text[0], "value": text[1], "raw": text})
        elif '->' in text:
            buttons.append( { "type": "swap", "from": text[0], "to": text[3], "raw": text})
        elif text == 'oct':
            buttons.append( { "type": "convert", "value": text, "raw": text})
        elif text == 'bksp':
            buttons.append( { "type" : "edit", "value": text, "raw": text})
        else:
            print(f"Parsing error: {text}")

    if debug:
        print(buttons)

    result = solve(buttons,3)

    print(f"Total: {result}")