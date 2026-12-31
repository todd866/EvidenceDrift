"""Mask trial identifiers and test SE linkage on Turner 2022 S7, within sheets."""
from decimal import Decimal, ROUND_HALF_EVEN
from hashlib import sha256
from pathlib import Path
import sys
import openpyxl

DIGEST = '1870eef01893ca6386caeed73b05c61a4d200f48cb5049c999d3f6b850680c97'


def fits(a, b, g, se, places, source_places=None):
    """Allow rounding in both displayed numbers. Closed intervals admit boundary ties."""
    if min(a, b) <= 0 or a + b <= 2 or se <= 0 or places < 0:
        raise ValueError("Invalid input")
    scale = 10**places
    def center(x):
        return 2 * int((abs(Decimal(str(x))) * scale).to_integral_value(rounding=ROUND_HALF_EVEN))
    x, y = center(g), center(se)
    # Coarsening a rounded source incurs an additional half-unit of source error.
    factor = 10**(source_places-places) if source_places and source_places > places else 1
    radius = factor + int(factor > 1)
    x, y, scale = x*factor, y*factor, scale*factor
    # Multiply both variance intervals by (2*scale)^2 * a*b * 2*(a+b-2).
    d = 2 * (a+b-2)
    base = (a+b) * d * (2*scale)**2
    return (base + max(0,x-radius)**2*a*b <= (y+radius)**2*a*b*d and
            base + (x+radius)**2*a*b >= max(0,y-radius)**2*a*b*d)


def perfect(graph, forbidden=None):
    """Bipartite matching by augmenting paths. No truth labels."""
    owner = {}
    def visit(i, seen):
        for j in sorted(graph[i]):
            if j in seen or (i,j) == forbidden:
                continue
            seen.add(j)
            if j not in owner or visit(owner[j], seen):
                owner[j] = i
                return True
        return False
    if all(visit(i, set()) for i in range(len(graph))):
        return {i:j for j,i in owner.items()}
    return None


def forced(graph):
    assignment = perfect(graph)
    if assignment is None:
        raise ValueError("No full assignment. Do not force a linkage.")
    return {i:j for i,j in assignment.items() if perfect(graph,(i,j)) is None}


def score(rows, places, source_places=None):
    # Reverse candidate order so row positions cannot serve as identifiers.
    sizes = [(a,b) for a,b,_,_ in reversed(rows)]
    graph = [{j for j,(a,b) in enumerate(sizes) if fits(a,b,g,se,places,source_places)} for _,_,g,se in rows]
    fixed = forced(graph) if perfect(graph) is not None else None
    truth = {i:len(rows)-1-i for i in range(len(rows))}
    missed = sum(j not in graph[i] for i,j in truth.items())
    wrong = sum(j != truth[i] for i,j in (fixed or {}).items())
    alone = sum(len(js)==1 for js in graph)
    decoy = sum(len(js-{truth[i]})==1 for i,js in enumerate(graph))
    return len(rows), missed, alone, len(fixed) if fixed is not None else "NA", wrong, decoy


def run(path):
    if sha256(path.read_bytes()).hexdigest() != DIGEST:
        raise ValueError("S7 snapshot changed")
    book = openpyxl.load_workbook(path, read_only=True, data_only=True)
    print("sheet places eligible excluded_truth unique forced wrong_forced lone_decoy_if_true_missing")
    for sheet in book:
        fda = sheet.title.startswith('FDA')
        rows = []
        for r in list(sheet.values)[1:]:
            a,b,g,se = (*r[3:5],*r[6:8]) if fda else (*r[6:8],*r[2:4])
            if all(x is None for x in (a,b,g,se)):
                continue
            if None in (a,b,g,se) or a+b != r[5 if fda else 8]:
                raise ValueError("Incomplete or inconsistent row")
            rows.append((a,b,g,se))
        for k in [6,5,4,3,2]:
            print(sheet.title, k, *score(rows,k,6), sep='\t')


if __name__ == '__main__':
    run(Path(sys.argv[1]))
