#!/usr/bin/env python3
"""
Entry point for the CSP graph-coloring solver (Python rewrite).

Usage:
    python csp_main.py csp_small.txt

Behavior and outputs match the original C++ implementation:
- Prints "SOLUTION: {1: 1, 2: 2, ...}" when solved
- Prints "failure" when unsolvable or on parse error
"""
import sys

from graph_parser import parse_graph
from solver import solve_csp
from utils import print_solution


def main(argv=None):
    argv = argv if argv is not None else sys.argv
    if len(argv) < 2:
        print("Usage: python csp_main.py <filename>")
        return 1

    filename = argv[1]
    try:
        graph = parse_graph(filename)
    except Exception:
        # mirror original behavior: on parse/IO errors print failure
        print("failure")
        return 0

    result = solve_csp(graph)
    print_solution(result)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())