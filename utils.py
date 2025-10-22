"""
Utility helpers: printing and consistency check.
Matches behavior of the original C++ csputils.h printing/consistency.
"""
from typing import Dict
from graph_parser import CSPGraph


class CSPResult:
    def __init__(self, solved: bool = False, assignment: Dict[int, int] = None):
        self.solved = solved
        self.assignment = dict() if assignment is None else dict(assignment)


def print_solution(result: CSPResult) -> None:
    if not result.solved:
        print("failure")
        return
    # print variables in ascending order for determinism
    items = sorted(result.assignment.items(), key=lambda it: it[0])
    inner = ", ".join(f"{v}: {c}" for v, c in items)
    print(f"SOLUTION: {{{inner}}}")


def is_consistent(var: int, color: int, g: CSPGraph, assignment: Dict[int, int]) -> bool:
    nbrs = g.adj.get(var, [])
    for n in nbrs:
        if n in assignment and assignment[n] == color:
            return False
    return True