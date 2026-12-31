"""Exploratory check of all exactly labelled Fisher Exact primary analyses."""
from posted_fetch import read, Path, key
from decimal import Decimal as D
from scipy.stats import fisher_exact, chi2_contingency

def matches(value,reported):
    if reported.startswith('<'):
        return value<float(reported[1:])
    tolerance=.5*10**D(reported).as_tuple().exponent if '.' in reported else 1e-12
    return abs(value-float(reported))<=tolerance+1e-13

def count(m,n,value):
    if m['paramType']=='COUNT_OF_PARTICIPANTS':
        assert 0<=int(value)<=n
        return int(value)
    u=m['unitOfMeasure'].lower()
    scale={'percentage of participants':100,'proportion of participants':1}[u]
    # Allow a missing trailing decimal zero for integral percentages.
    tol=D('0.5')*D(10)**min(-1,D(value).as_tuple().exponent) if scale==100 else D('0.005')
    candidates=[k for k in range(n+1) if abs(D(k*scale)/n-D(value))<=tol]
    if len(candidates)==1:
        return candidates[0]

def check(k,m,a):
    if k=='NCT04799158':
        return 'skip repeated episodes'
    if k=='NCT03034863':
        assert '0/19' in a['statisticalComment'] and '2/20' in a['statisticalComment']
        tab=[[0,19],[2,18]]
    else:
        ids=a['groupIds']
        assert len(ids)==2 and len(m['denoms'])==1
        ns={d['groupId']:int(d['value']) for d in m['denoms'][0]['counts']}
        assert len(m['classes'])==1
        cats=m['classes'][0]['categories']
        assert len(cats)==1 or k=='NCT01543490'
        v={d['groupId']:d['value'] for d in cats[0]['measurements']}
        tab=[]
        for g in ids:
            n=ns[g]
            c=count(m,n,v[g])
            if c is None:
                return 'skip no unique count'
            tab.append([c,n-c])
    p=a['pValue']
    f=[float(fisher_exact(tab,alternative=t).pvalue) for t in ('two-sided','less','greater')]
    label='two' if matches(f[0],p) else 'one' if any(matches(x,p) for x in f[1:]) else 'unresolved'
    pearson=chi2_contingency(tab,correction=False).pvalue
    return f'{label} {tab} {p} {f[0]:.7g} {min(f[1:]):.7g} {pearson:.7g}'

if __name__=='__main__':
    print('trial table analysis match table_counts reported two_sided smaller_tail Pearson')
    for f in sorted(Path('posted').glob('*.json')):
        for x in sorted(read(f)['studies'],key=key):
            for i,m in enumerate(x['resultsSection']['outcomeMeasuresModule']['outcomeMeasures'],1):
                if m['type']=='PRIMARY':
                    for j,a in enumerate(m.get('analyses',[]),1):
                        if a.get('statisticalMethod')=='Fisher Exact':
                            print(key(x),i,j,check(key(x),m,a))
