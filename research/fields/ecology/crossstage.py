"""Bound waiting times from round-level moments and archived crossover counts."""
from bisect import bisect_left,bisect_right
from hashlib import sha256
from pathlib import Path
import sys
import openpyxl
from crosswait import load


def integer(x):
    assert abs(x-round(x))<1e-6
    return round(x)


def candidates(n,avg,sd,done):
    # Return cumulative counts BELOW each of levels 1, 2 and 3.
    d=integer(n*(3-avg)+done)
    b=integer((n*((3-avg)**2+sd**2)-done-d)/2)
    for z in range(max(0,(2*b-d+2)//3),min(b//3,n-done-d+b)+1):
        yield (z,b-2*z,d-b+z)


def advance(prev,states):
    # Only nondecreasing scores are allowed. Sum the first cumulative
    # count along each path. The other sums are affine functions of it.
    nxt={}
    for s in states:
        allowed=[v for p,v in prev.items() if all(a>=b for a,b in zip(p,s))]
        if allowed:
            nxt[s]=(s[0]+min(x for x,y in allowed),s[0]+max(y for x,y in allowed))
    return nxt


def analyze(name,rows,waits):
    n=len(waits)
    assert n==1000
    prev={(n,n,n):(0,0)}
    offset1=offset2=failures=uncertain=0
    last=0
    for t,(avg,sd) in enumerate(rows,1):
        done=bisect_left(waits,t)
        states=list(candidates(n,avg,sd,done))
        assert states
        if not list(candidates(n,avg,sd,bisect_right(waits,t))):
            failures+=1
        z,m,k=states[0]
        offset1+=m+2*z
        offset2+=k-z
        prev=advance(prev,states)
        assert prev
        if len(states)>1:
            uncertain+=1
            last=t
        if t in (2,5,10,20,40,100,500):
            print(name,t,'below3_min_max at3_min_max done',states[0][2],states[-1][2],
                  n-done-states[-1][2],n-done-states[0][2],done)
    # Later unreported rounds can only be at level 3 or 4.
    assert list(prev)==[(0,0,0)]
    lo,hi=prev[(0,0,0)]
    print(name,'incompatible_inclusive ambiguous_rows last_ambiguous',failures,uncertain,last)
    print(name,'mean rounds below1 below2 below3 at3 total')
    for x in sorted({lo,hi}):
        early=offset2+x
        print(name,x/n,(offset1-2*x)/n,early/n,(sum(waits)-early)/n,sum(waits)/n)
    return (offset2+lo,offset2+hi,sum(waits))


def run(root):
    times=load(root/'S1.xlsx')
    path=root/'S2.xlsx'
    assert sha256(path.read_bytes()).hexdigest()=='5214a135fe5843c8da89abf7bc8e4629422433fe439d672bdc12f1f7b00b0dfc'
    wb=openpyxl.load_workbook(path,read_only=True)
    header,*body=wb.worksheets[0].values
    wb.close()
    assert [r[0] for r in body]==list(range(1,2912))
    bounds={}
    for j in (1,3,5,7):
        name=header[j][:-3]
        assert header[j:j+2]==(name+'avg',name+'sd')
        bounds[name]=analyze(name,[r[j:j+2] for r in body],times[name])
    for g in ('did','dja'):
        l,h,a=bounds[g+'ful']
        m,n,b=bounds[g+'kin']
        print(g,'full minus kin, below3 interval, at3 interval, total',
              (l-n)/1000,(h-m)/1000,(a-b-h+m)/1000,(a-b-l+n)/1000,(a-b)/1000)


if __name__=='__main__':
    run(Path(sys.argv[1]))
