"""FDA 21-992 StatR PDF pp.60-61, tables 3.5 and 3.6. HAM-D-17."""
from decimal import Decimal as D
from itertools import product

# Magnitudes of printed falls in score. Preserve each cell's precision.
# Placebo, desvenlafaxine, venlafaxine ER (where included).
means={
    309:[('12.5','13.4','13.8'),('12.8','16.4','14.9')],
    317:[('9.78','10.5','12.6'),('10.7','12.4','13.8')],
    320:[('7.48','9.08'),('7.87','10.7')]}
# Against placebo: LOCF, observed, mixed, ETRANK.
p={309:('.381','<.001','.011','.028'),
   317:('.488','.173','.074','.353'),
   320:('.078','.008','.012','<.001')}
def bounds(s):
    v=D(s)
    h=D(5).scaleb(v.as_tuple().exponent-1)
    return (v-h,v+h)
def contrast(a,b):
    return minmax([x-y for x,y in product(bounds(a),bounds(b))])
def minmax(vals):
    return min(vals),max(vals)
for study,(locf,oc) in means.items():
    advantages=[D(t[1])-D(t[0]) for t in (locf,oc)]
    change=advantages[1]-advantages[0]
    assert contrast(oc[1],oc[0])[0]>contrast(locf[1],locf[0])[1]
    hits=[D(v.lstrip('<'))<D('.05') for v in p[study]]
    assert not hits[0] and sum(hits)==(0 if study==317 else 3)
    print(study,*advantages,change,hits)
    if len(locf)==3:
        x,y=[contrast(t[1],t[2]) for t in (locf,oc)]
        print('DVS minus venlafaxine improvement bounds',x,y)
        assert x[1]<0
        assert (y[0]>0 if study==309 else y[1]<0)
