"""Exact marginal bounds for a two-coefficient Wald contrast from one fit."""
import csv
import sys
from fractions import Fraction as F
from pathlib import Path


def envelope(a, sa, b, sb, sign, unit=F(1,1000), critical=F(196,100)):
    """Independent rounding boxes, common print step, unknown correlation in [-1,1]."""
    if sign not in (-1,1) or unit < 0 or min(sa,sb) < unit/2 or critical <= 0:
        raise ValueError('bad contrast')
    estimate = a + sign*b
    floor = max(0,abs(sa-sb)-unit)
    ceiling = sa+sb+unit
    small = max(0,abs(estimate)-unit)
    large = abs(estimate)+unit
    status = ('always_excludes_zero' if small > critical*ceiling
              else 'never_excludes_zero' if large <= critical*floor
              else 'depends')
    return estimate, floor, ceiling, large/floor if floor else None, status


def rows(records):
    seen = {}
    for r in records:
        key = r['table'],r['column'],r['measure'],r['lag']
        if key in seen:
            raise ValueError('duplicate coefficient')
        a,sa,b,sb = (F(r[k]) for k in ('base','se_base','change','se_change'))
        seen[key] = b,sb
        yield (*key,'post',*envelope(a,sa,b,sb,1))
    for (table,col,measure,lag),(b,sb) in seen.items():
        if lag=='1':
            a,sa = seen[table,col,measure,'3']
            yield (table,col,measure,'3-1','change_difference',*envelope(a,sa,b,sb,-1))


def main():
    with Path(__file__).with_name('report_card.csv').open() as stream:
        w = csv.writer(sys.stdout,lineterminator='\n')
        w.writerow('table column measure lag contrast estimate se_min se_max abs_z_max status'.split())
        for row in rows(csv.DictReader(stream)):
            w.writerow(['unbounded' if x is None else round(float(x),6)
                        if isinstance(x,F) else x for x in row])


if __name__ == '__main__':
    main()
