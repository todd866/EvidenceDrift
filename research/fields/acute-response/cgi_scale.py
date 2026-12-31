"""Glassman JAMA 2002 Table 6 versus Wan BMC Psychiatry 2025 Figure 2B."""
from contextlib import redirect_stdout
from io import StringIO
from math import sqrt, hypot, erfc
with redirect_stdout(StringIO()):
    from wan_path import pool, rows

# n, n, mean and parentheses per group. No independent replication across strata.
table = {
    "all CGI": (186,183,2.57,.06,2.75,.07),
    "all HAM": (186,183,-8.4,.41,-7.6,.41),
    "recurrent CGI": (96,90,2.49,.09,2.80,.09),
    "recurrent HAM": (96,90,-9.8,.59,-7.6,.61),
    "severe CGI": (50,40,2.41,.13,2.98,.12),
    "severe HAM": (50,40,-12.3,.88,-8.9,.98),
}


def contrast(row, as_se=False):
    a,b,x,s,y,t = row
    if as_se:
        s,t = s*sqrt(a),t*sqrt(b)
    sd = sqrt(((a-1)*s*s+(b-1)*t*t)/(a+b-2))
    d = (x-y)/sd
    half = 1.96*sqrt(1/a+1/b+d*d/(2*(a+b)))
    return tuple(round(v,2) for v in (d,d-half,d+half))


matches = []
for name,row in table.items():
    for as_se in (False,True):
        estimate = contrast(row,as_se)
        print(name,'SE' if as_se else 'SD',estimate)
        if estimate == rows['Glassman']:
            matches.append((name,as_se))
assert matches == [('all CGI',False)]
print('independent SE check',erfc(.18/hypot(.06,.07)/sqrt(2)))
for label,value in [('printed',rows['Glassman']),('omit',None),
                    ('CGI scenario',contrast(table['all CGI'],True))]:
    for keep in (True,False):
        data = rows.copy()
        if not keep:
            data.pop('Vasiuk')
        if value is None:
            data.pop('Glassman')
        else:
            data['Glassman'] = value
        print(label,'keep Vasiuk',keep,pool(data))
