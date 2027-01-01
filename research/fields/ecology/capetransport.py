"""Klasies River C1, Brenner et al. Table 3. MNI and centigrams."""
from fractions import Fraction as F
from itertools import combinations
from math import sqrt, comb
from capeharvest import ROWS

# Shell Midden One, BOS One and Two, BOS Three, SBLS
LAYERS = tuple(reversed(ROWS))
DATA = {
    'Dinoplax': ((0,0),(3,1100),(1,40),(2,1270)),
    'Turbo': ((94,103600),(22,24300),(31,20440),(6,4850)),
    'Cymbula': ((1,1179),(1,8450),(3,2560),(3,1970)),
    'Diloma': ((1,930),(34,10550),(10,3660),(3,3370)),
    'Donax': ((1,560),(1,260),(1,110),(1,1110)),
    'Perna': ((82,45380),(64,41900),(14,5610),(18,11540)),
    'Haliotis': ((4,36920),(2,1160),(0,0),(0,0)),
    'argenvillei': ((2,3930),(1,415),(1,1910),(0,0)),
    'Burnupena': ((10,1111),(25,6680),(4,1030),(11,3400)),
    'longicosta': ((1,30),(2,820),(0,0),(1,120)),
    'Patella': ((1,4980),(2,4131),(2,600),(4,8870)),
    'Other': ((1,110),(4,230),(1,260),(1,60)),
}


def changes(i,j,cut=1):
    out = {}
    for name,row in DATA.items():
        a,b = row[i]
        c,d = row[j]
        if min(a,c)>=cut and name!='Other':
            out[name] = (F(a,c),F(b,d),F(b*c,a*d))
    return out


def span(values):
    return max(values)/min(values)


def pair(first,second):
    # Rows are layers, columns are Perna and Burnupena.
    def cell(name,group):
        return tuple(map(sum,zip(*(DATA[name][j] for j in group))))
    a,b,c,d = [cell(name,group) for group in (first,second)
               for name in ('Perna','Burnupena')]
    return tuple(zip(a,b,c,d))


def odds(row):
    a,b,c,d = row
    return F(a*d,b*c)


def reference(counts,theta):
    # Conditional independent Poisson model, fixed row/column totals.
    a,b,c,d = counts
    n,m,k = a+b,c+d,a+c
    w = {i:comb(n,i)*comb(m,k-i)*theta**i
         for i in range(max(0,k-m),min(n,k)+1)}
    total = sum(w.values())
    return sum(i*p for i,p in w.items())/total,sum(p for p in w.values() if p<=w[a])/total


def main():
    for i,k in enumerate(LAYERS):
        print(k,'row sums minus published MNI and centigrams',
              *(sum(r[i][m] for r in DATA.values())-ROWS[k][m+1][-1] for m in range(2)))
    print('SMONE/BOS12 count mass grams-per-MNI')
    for key,v in changes(0,1).items():
        print(key,*(round(float(x),5) for x in v))
    for i,j in combinations(range(4),2):
        for cut in (1,5,10):
            data = changes(i,j,cut)
            if len(data)<2:
                continue
            factors = [span(v) for v in zip(*data.values())]
            print(LAYERS[i],LAYERS[j],cut,len(data),*(round(float(x),4) for x in factors),
                  round(sqrt(factors[2]),4))
    for indices in ((1,),(1,2),(1,2,3)):
        counts,mass = pair((0,),indices)
        print('Perna / Burnupena vs',indices,'MNI OR, mass OR, ratio',
              *(round(float(x),5) for x in (odds(counts),odds(mass),odds(mass)/odds(counts))))
        for theta in (F(1),odds(mass)):
            print('reference mean and probability-ordered tail',
                  *(round(float(x),6) for x in reference(counts,theta)))
    counts,mass = pair((0,),(1,))
    print('illustrative harvest change, relative count and mass yield changes')
    for h in (1,2,odds(counts),sqrt(odds(counts)*odds(mass)),odds(mass)):
        print(*(round(float(x),5) for x in (h,odds(counts)/h,odds(mass)/h)))
    print('sums by taxon',[(k,sum(x for x,y in v),sum(y for x,y in v)) for k,v in DATA.items()])


if __name__ == '__main__':
    main()
