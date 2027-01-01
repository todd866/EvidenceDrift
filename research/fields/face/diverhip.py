"""Recalculate Jeju hip contrasts from published aggregates only."""
from math import sqrt
import re
import sys
import pymupdf
from scipy.stats import t

def interval(effect, parts):
    v=sum(x for x,df in parts)
    df=v*v/sum(x*x/d for x,d in parts)
    h=t.ppf(.975,df)*sqrt(v)
    return '%.4f [%.4f, %.4f]'%(effect,effect-h,effect+h)

def paired(x,n,rho):
    a,b,u,v=x
    return ((u*u+v*v-2*rho*u*v)/n,n-1)

def run(doc):
    text=[''.join(p.get_text().split()) for p in doc]
    assert '농업45명' in text[3] and '농업23명' in text[3]
    assert '54.43±8.9354.07±8.55' in text[3]
    assert '(N=61)(N=61)(N=16)(N=16)(N=45)(N=45)' in text[4]
    cells=re.findall(r'±?0\.\d{3}',text[4].split('Table4.')[1])
    assert len(cells)==45
    for i,(name,dc,cc,age_r,hours,pval) in enumerate([
        ('neck',1.367,1.027,-.556,-.090,.885),
        ('trochanter',1.009,.859,-.610,-.199,.223),
        ('Ward',1.316,.987,-.679,-.104,.783)]):
        row=cells[15*i:15*i+15]
        means=[float(x) for x in row if not x.startswith('±')]
        sd=[float(x[1:]) for x in row if x.startswith('±')]
        assert len(sd)==6 and len(means)==9
        if i==1: # premenopause p appears after four SDs in the PDF text
            assert means.pop()==.004
            means.insert(5,.004)
        groups=[(*means[3*j:3*j+2],*sd[2*j:2*j+2]) for j in range(3)]
        allg,pre,post=groups
        for j in range(2):
            mean=(16*pre[j]+45*post[j])/61
            spread=sqrt((15*pre[j+2]**2+44*post[j+2]**2+16*45/61*(pre[j]-post[j])**2)/60)
            assert abs(mean-allg[j])<.0011 and abs(spread-allg[j+2])<.0015
        a,b,c=[g[0]-g[1] for g in groups]
        print(name,'overall, pre, post, pre share of weighted gap',
              '%.3f %.3f %.3f %.4f'%(a,b,c,16*b/(16*b+45*c)))
        for r in (-.5,0,.5):
            print('rho',r,'overall',interval(a,[paired(allg,61,r)]),
                  'pre minus post',interval(b-c,[paired(pre,16,r),paired(post,45,r)]))
        assert ('%.3f'%age_r) in text[5] and ('%.3f'%hours) in text[5]
        assert ('%.3f'%pval) in text[5].split('Table6.')[1]
        assert all(('%.3f'%z) in text[6] for z in (dc,cc))
        slopes=[(allg[0]-dc)/54.43,(allg[1]-cc)/54.07]
        assert abs(slopes[0]-age_r*allg[2]/8.93)<.0001
        parts=[(((y/x)**2-s*s)/59,59) for y,x,s in zip(allg[2:],(8.93,8.55),slopes)]
        print('age slopes per decade %.4f %.4f'%(10*slopes[0],10*slopes[1]),
              'difference',interval(10*(slopes[0]-slopes[1]),[(v*100,d) for v,d in parts]))
        print('annual hours r and adjusted p',hours,pval)
if __name__=='__main__':
    with pymupdf.open(sys.argv[1]) as doc:
        run(doc)
