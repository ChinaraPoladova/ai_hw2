"""
AC-3 algorithm and revise for != constraint.

Functions:
- revise(X, Y, domain): removes values from domain[X] that have no support in domain[Y].
- ac3(domain, g): runs AC-3 on the queue of all arcs in graph g.
"""
from collections import deque
from typing import Dict, List

from graph_parser import CSPGraph


def revise(X: int, Y: int, domain: Dict[int, List[int]]) -> bool:
    """
    Return True if domain[X] was reduced.
    A value x in domain[X] is supported iff there exists y in domain[Y] with y != x.
    """
    revised = False
    domX = domain.get(X, [])
    domY = domain.get(Y, [])
    new_dom = []
    for x in domX:
        supported = False
        for y in domY:
            if x != y:
                supported = True
                break
        if supported:
            new_dom.append(x)
        else:
            revised = True
    if revised:
        domain[X] = new_dom
    return revised


def ac3(domain: Dict[int, List[int]], g: CSPGraph) -> bool:
    """
    Run AC-3. Return False if any domain becomes empty, True otherwise.
    """
    q = deque()
    for X, neighbors in g.adj.items():
        for Y in neighbors:
            q.append((X, Y))

    while q:
        X, Y = q.popleft()
        if revise(X, Y, domain):
            if not domain.get(X):  # empty after revise
                return False
            for Z in g.adj.get(X, []):
                if Z == Y:
                    continue
                q.append((Z, X))
    return True