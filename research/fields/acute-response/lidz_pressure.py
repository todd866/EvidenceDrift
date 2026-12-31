"""Lidz et al. 1997 p369 and 1998 Table 2 and pp1256–57. Aggregates only."""
from math import log, erfc, sqrt
from scipy.stats import fisher_exact

def rounds(k,n,tenths):
    return (2*tenths-1)*n <= 2000*k < (2*tenths+1)*n

freq=[(96,568),(106,616),(15,88),(49,285),(11,64),(32,186),(39,228),(57,331),(10,58)]
denoms=[[n for n in range(k,201) if rounds(k,n,p)] for k,p in freq]
print('candidate denominators up to 200',denoms)
assert [i for i,ns in enumerate(denoms) if min(ns)>171]==[1,3,5,7]
print('middle if 65% of 171', [k for k in range(172) if 129*171<=200*k<131*171])

def site(row1,row2,reported):
    n,m=sum(row1),sum(row2)
    cells=[(x,r*(a+b)/(n+m)) for a,b in zip(row1,row2) for x,r in [(a,n),(b,m)]]
    pearson=sum((x-e)**2/e for x,e in cells)
    g=2*sum(x*log(x/e) for x,e in cells if x)
    print(row1,row2,'Pearson, G, p(G), Fisher, p(printed)',pearson,g,erfc(sqrt(g/2)),
          fisher_exact([row1,row2]).pvalue,erfc(sqrt(reported/2)))
assert [a for a in range(43) if rounds(a,42,762)]==[32]
assert rounds(32+15,57,825)
site([32,10],[15,0],6.84)
assert [a for a in range(56) if rounds(a,55,927)]==[51]
assert [a for a in range(19) if rounds(a,18,611)]==[11]
assert rounds(51+11,73,849)
site([51,4],[11,7],9.16)
