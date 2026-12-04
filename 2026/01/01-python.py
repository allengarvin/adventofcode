#!/usr/bin/python3

import sys, argparse, operator, re, functools, collections

def main(args):
    nums = [int(x) for x in open(args.file)]
    cnums = collections.Counter(nums)
    maxes = sorted(list(cnums.values()))[-3:]
    leasts = sorted(list(cnums.values()))[:3]
    print(functools.reduce(operator.mul, [k for k, v in cnums.items() if v in maxes]))
    print(functools.reduce(operator.mul, [k for k, v in cnums.items() if v in leasts]))
    

if __name__ == "__main__":
    day = sys.argv[0].split("-")[0]
    ap = argparse.ArgumentParser(description="2026 Day {0} AOC: Dusty shed".format(day))
    ap.add_argument("file", help="Input file", default=day + "-input.txt", nargs="?")
    main(ap.parse_args())
    
