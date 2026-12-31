"""Audit S7 dose parsing separately from the choice of vilazodone trials."""
from pathlib import Path
import sys
from math import sqrt, isclose
from order import dl, extract, hashlib, openpyxl


def phase_gap(data, early, late, tau):
    """Independent trial estimates with fixed within-phase heterogeneity SD."""
    w = {k: 1 / (se**2 + tau**2) for k, (_, se) in data.items()}
    a, b = (sum(w[k] for k in group) for group in (early, late))
    gap = (sum(w[k]*data[k][0] for k in late)/b
           - sum(w[k]*data[k][0] for k in early)/a)
    se_gap = sqrt(1/a + 1/b)

    # Check the break-even gap independently via the trial-level linear weights.
    def pooled_mse(delta):
        variance = sum((w[k]/(a+b))**2 * (data[k][1]**2 + tau**2) for k in w)
        bias = sum(w[k]/(a+b) * delta for k in early)
        return variance + bias**2

    assert isclose(pooled_mse(se_gap), 1/b)
    assert pooled_mse(0) < 1/b < pooled_mse(-2*se_gap)
    return gap, gap-1.96*se_gap, gap+1.96*se_gap, se_gap, pooled_mse(.2)*b


def audit(path):
    if hashlib.sha256(path.read_bytes()).hexdigest() != '1870eef01893ca6386caeed73b05c61a4d200f48cb5049c999d3f6b850680c97':
        raise ValueError('Unexpected S7 version')
    book = openpyxl.load_workbook(path, data_only=True)
    f, j = book.worksheets[:2]
    before = extract(f), extract(j)
    for sheet, address in [(f, 'C18'), (j, 'E17')]:
        cell = sheet[address]
        row = sheet[cell.row]
        assert row[0].value.strip().lower() == 'vilazodone' and str(row[1].value) == '247'
        assert cell.is_date and cell.value.isoformat().startswith('2021-05-20')
        cell.value = '5-20'  # FDA summary review, Table 2. Never save over S7.
    assert before == (extract(f), extract(j))
    data = {code: v for (drug, code), v in before[0].items() if drug == 'vil'}
    early = ['245', '246', '247', '248']
    late = ['CLDA-07-DP-02', 'GNSC-04-DP-02']
    assert set(data) == set(early + late)
    for name, ids in [('all', early + late), ('drop247', [i for i in data if i != '247']),
                      ('II', early), ('III', late)]:
        print(name, len(ids), 'g, lower, upper', *dl([data[i] for i in ids])[:3])
    print("tau, III minus II, lower, upper, break-even, MSE ratio at true gap .2")
    for tau in (0, .1, .2):
        print(tau, *phase_gap(data, early, late, tau))


if __name__ == '__main__':
    audit(Path(sys.argv[1]))
