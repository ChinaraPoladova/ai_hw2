"""
Top-level solver: initialize domains, run AC-3, then backtrack.
Returns a CSPResult-like object (from utils.CSPResult).
"""
from typing import Dict, List
from utils import CSPResult
from ac3 import ac3
from backtrack import backtrack


def solve_csp(g) -> CSPResult:
    # domain: var -> list of possible colors
    domain: Dict[int, List[int]] = {}
    for v in g.variables:
        domain[v] = list(range(1, g.k + 1))

    # initial AC-3
    if not ac3(domain, g):
        return CSPResult(solved=False, assignment={})

    assignment: Dict[int, int] = {}
    solved = backtrack(assignment, domain, g)

    result = CSPResult()
    result.solved = solved
    if solved:
        # create full assignment: prefer explicit assignment, otherwise use domain singleton
        for v in g.variables:
            if v in assignment:
                result.assignment[v] = assignment[v]
            else:
                dom = domain.get(v, [])
                if dom:
                    result.assignment[v] = dom[0]
    return result