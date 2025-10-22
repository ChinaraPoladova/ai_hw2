"""
Graph parser for CSP input.

Input format:
- First non-comment line: colours=<k>  (or colors=<k>)
- Remaining lines: u,v  (integers)
- Ignore blank lines and lines starting with '#'
- Allows single-integer lines to declare isolated vertices
"""
from typing import Dict, List, Set
import pathlib


class CSPGraph:
    def __init__(self):
        # adjacency: int -> list[int] (mirrors original C++ vector<int>)
        self.adj: Dict[int, List[int]] = {}
        # deterministic list of variables (sorted later)
        self.variables: List[int] = []
        self.k: int = 0


def parse_graph(path: str) -> CSPGraph:
    p = pathlib.Path(path)
    if not p.exists():
        raise FileNotFoundError(f"Input file not found: {path}")

    graph = CSPGraph()
    seen_colors = False

    with p.open("r", encoding="utf-8") as fh:
        for raw in fh:
            line = raw.strip()
            if not line or line.startswith("#"):
                continue

            if not seen_colors:
                low = line.lower()
                if low.startswith("colours=") or low.startswith("colors="):
                    idx = line.find("=")
                    if idx == -1:
                        raise ValueError("Invalid colours line")
                    rhs = line[idx + 1 :].strip()
                    graph.k = int(rhs)
                    if graph.k < 1:
                        raise ValueError("Invalid color count")
                    seen_colors = True
                    continue
                else:
                    raise ValueError("Missing colours= line")

            # After colours: parse edges or single vertex
            parts = [p.strip() for p in line.split(",")]
            if len(parts) >= 2:
                try:
                    a = int(parts[0])
                    b = int(parts[1])
                except ValueError:
                    # ignore malformed lines to mirror original behavior
                    continue
                graph.adj.setdefault(a, []).append(b)
                graph.adj.setdefault(b, []).append(a)
            elif len(parts) == 1:
                try:
                    v = int(parts[0])
                except ValueError:
                    continue
                graph.adj.setdefault(v, [])

    # produce deterministic variables list sorted ascending
    vars_sorted = sorted(graph.adj.keys())
    graph.variables = vars_sorted

    # ensure adjacency lists exist for all variables
    for v in graph.variables:
        graph.adj.setdefault(v, [])

    return graph