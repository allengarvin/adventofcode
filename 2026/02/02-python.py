#!/usr/bin/python3

import sys, argparse, operator, re

def color(ch):
    return {"r":"red", "o":"orange", "b":"blue", "v":"violet", "g":"green", "y":"yellow"}[ch]

def run_program(program):
    tape = "roygbv" * len(program)
    pc = 0

    for char in program:
        step = tape[pc+1:].index(char) + 1
        pc += step

    return pc


def main(args):
    program = open(args.file).read().strip()

    print(run_program(program))
    
    colors = {"o":5, "y":4, "g":3, "b":2, "v":1, "r":0}
    print(run_program(sorted(program, key=lambda c: colors[c])))
        

if __name__ == "__main__":
    day = sys.argv[0].split("-")[0]
    ap = argparse.ArgumentParser(description="2026 Day {0} AOC: Fulminating Farmland".format(day))
    ap.add_argument("file", help="Input file", default=day + "-input.txt", nargs="?")
    main(ap.parse_args())
    
