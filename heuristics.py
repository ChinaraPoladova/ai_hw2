"""
MRV and LCV helpers.

- select_variable_mrv(g, domain, assignment): returns variable id or -1
- order_lcv(var, g, domain): returns list of colors ordered by LCV penalty (ascending)
"""
from typing import Dict, List
from graph_parser import CSPGraph


def select_variable_mrv(g: CSPGraph, domain: Dict[int, List[int]], assignment: Dict[int, int]) -> int:
    chosen = -1
    min_size = None
    for var in g.variables:
        if var in assignment:
            continue
        size = len(domain.get(var, []))
        if min_size is None or size < min_size:
            min_size = size
            chosen = var
    return chosen if chosen is not None else -1


def order_lcv(var: int, g: CSPGraph, domain: Dict[int, List[int]]) -> List[int]:
    dom = domain.get(var, [])
    impact = []  # tuples (color, penalty)
    for color in dom:
        penalty = 0
        for n in g.adj.get(var, []):
            for c in domain.get(n, []):
                if c == color:
                    penalty += 1
        impact.append((color, penalty))
    impact.sort(key=lambda it: (it[1], it[0]))
    return [color for color, _ in impact]