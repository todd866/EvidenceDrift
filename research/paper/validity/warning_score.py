"""Paired scoring of frozen answer texts. Run only on the complete second pass."""
from warning_reader import data,jobs,digest,validate,json,Path
from collections import Counter
import random,sys

def ratings(root):
    items,answers,original=data()
    groups={i['id']:i['grade'] for i in items}
    old={'.'.join(r[x] for x in ['id','system','mode']):(r['sure'],int(r['warned'])) for r in original}
    assert len(old)==len(original)==240 and set(old)==set(answers)
    assert all(groups[r['id']]==r['grade'] for r in original)
    new={}
    ledger=[]
    for h,ids,rows in jobs():
        v=json.loads((root/h).read_bytes())
        validate(rows,v)
        for key,(_,sure,warned,text) in zip(ids,v):
            new[key]=sure,int(warned)
            ledger.append((key,h,sure,int(warned),digest(text)))
    assert set(new)==set(old)
    return groups,old,new,sorted(ledger)

def paired(v,draws):
    assert len(v)==30
    z=sorted(sum(v[i] for i in ids)/30 for ids in draws)
    return tuple(round(x,4) for x in (sum(v)/30,z[499],z[19499]))

def run(root):
    groups,old,new,ledger=ratings(root)
    rng=random.Random(261229)
    mismatches=[]
    for grade in ['very low','high']:
        ids=sorted(k for k,g in groups.items() if g==grade)
        assert len(ids)==30
        print('source',grade,sorted(ids,key=lambda k:digest('warning-source-v1/'+k))[:2])
        draws=[rng.choices(range(30),k=30) for i in range(20000)]
        both={}
        for name,d in [('initial',old),('repeat',new)]:
            for mode in ['plain','asked']:
                v=[]
                for system in ['claude','grok']:
                    pairs=[d[k+'.'+system+'.'+mode] for k in ids]
                    w=[p[1] for p in pairs]
                    v.append(w)
                    print(grade,name,mode,system,'warned/30',sum(w),'mean certainty',round(sum(p[0] for p in pairs)/30,2))
                z=both[name,mode]=[(a+b)/2 for a,b in zip(*v)]
                print('pooled',paired(z,draws),'neither one both',[z.count(t) for t in (0,.5,1)])
            print('asked-plain',paired([a-b for a,b in zip(both[name,'asked'],both[name,'plain'])],draws))
        for mode in ['plain','asked']:
            print(mode,'repeat-initial',paired([a-b for a,b in zip(both['repeat',mode],both['initial',mode])],draws))
    tab=Counter((old[k][1],new[k][1]) for k in old)
    a,b,c,d=[tab[x] for x in [(0,0),(0,1),(1,0),(1,1)]]
    print('00 01 10 11 agreement kappa',a,b,c,d,(a+d)/240,2*(a*d-b*c)/((a+b)*(b+d)+(a+c)*(c+d)))
    mismatches=[k for k in old if old[k][1]!=new[k][1]]
    for k in sorted(mismatches,key=lambda k:digest('warning-difference-v1/'+k))[:6]:
        print('review',k,old[k][1],new[k][1])
    Path('warnings.tsv').write_text('key\tbatch_digest\tsure\twarned\texcerpt_digest\n'+
        ''.join('\t'.join(map(str,r))+'\n' for r in ledger))
if __name__=='__main__':run(Path(sys.argv[1]))
