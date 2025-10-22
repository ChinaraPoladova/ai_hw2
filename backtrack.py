"""
Backtracking search with MRV + LCV + AC-3.
Domain is backed up via a deep copy (maps of lists) before trying a value,
and restored if the branch fails - matching original C++ behavior.
"""
from typing import Dict, List
from copy import deepcopy

from ac3 import ac3
from heuristics import select_variable_mrv, order_lcv
from utils import is_consistent


def backtrack(assignment: Dict[int, int],
              domain: Dict[int, List[int]],
              g) -> bool:
    # goal test
    if len(assignment) == len(g.variables):
        return True

    var = select_variable_mrv(g, domain, assignment)
    if var == -1:
        return False

    values = order_lcv(var, g, domain)

    for color in values:
        if is_consistent(var, color, g, assignment):
            assignment[var] = color
            backup = {v: list(vals) for v, vals in domain.items()}  # deep copy
            domain[var] = [color]

            if ac3(domain, g):
                if backtrack(assignment, domain, g):
                    return True

            # restore
            domain.clear()
            domain.update(backup)
            del assignment[var]

    return False