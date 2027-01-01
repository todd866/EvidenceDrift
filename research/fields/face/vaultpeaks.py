"""Cross-rank variants near four forehead markers in a separate heel scan."""
from pathlib import Path
from hashlib import file_digest
import gzip
import sys
from pyliftover import LiftOver
from phasecheck import lines
from vaultlookup import BASE, linear, get
from vaultbridge import data

RADIUS=250000
SEEDS={'rs55696509':11,'rs970797':5,'rs2417867':5,'rs17101923':11}


def scan(root,segment,c,pos):
    study='GCST'+str(90270326+segment)
    url=f'{BASE}/{study}/harmonised/{study}.h.tsv.gz'
    assert f'(segment {segment})' in get(root,url+'-meta.yaml').decode()
    offsets=linear(get(root,url+'.tbi'))[c]
    lo,hi=pos-RADIUS,pos+RADIUS
    addr=offsets[(lo-1)//16384]
    out={}
    for line in lines(get(root,url,addr>>16),addr%65536):
        row=line.decode().split()
        assert row[0]==c
        x=int(row[1])
        if x>hi:
            return out
        if x>=lo and row[8].startswith('rs') and len(row[2])==len(row[3])==1:
            key=(x,row[8],''.join(sorted(row[2:4])))
            assert key not in out
            out[key]=float(row[7])
    raise ValueError('incomplete range')


def mapped(lift,c,pos):
    result=lift.convert_coordinate('chr'+c,pos-1)
    if len(result)==1:
        chrom,x,strand,_=result[0]
        if chrom=='chr'+c and strand=='+':
            return x+1


def join(root):
    _,pairs=data(root)
    centers={x[2]:(str(x[0]),x[1]) for _,x,_ in pairs if x[2] in SEEDS}
    lift=LiftOver(str(root/'chain.gz'))
    back=LiftOver(str(root/'reverse.gz'))
    targets={}
    allvault={}
    for seed,segment in SEEDS.items():
        c,pos=centers[seed]
        center=mapped(lift,c,pos)
        rows=scan(root,segment,c,center)
        allvault[seed]=rows
        for (x,r,a),p in rows.items():
            y=mapped(back,c,x)
            if y and mapped(lift,c,y)==x:
                key=(c,y,r,a)
                assert key not in targets
                targets[key]=(seed,x-center,p)
        print(seed,c,pos,center,len(rows),sum(t[0]==seed for t in targets.values()),flush=True)
    with (root/'heel.gz').open('rb') as f:
        assert file_digest(f,'sha256').hexdigest()=='bb5fa6e079a06f9129ae37f94f11f1feb90bb04f995f3c4544a4e6ac3f8fc4ac'
    ids={key[2].encode() for key in targets}
    found={s:{} for s in SEEDS}
    with gzip.open(root/'heel.gz','rb') as f:
        assert f.readline().split()[-3:]==[b'P.I',b'P.NI',b'N']
        for line in f:
            if line.split(b'\t',2)[1] not in ids:
                continue
            _,r,c,pos,a,b,freq,info,_,_,_,pi,pni,n=line.decode().split()
            key=(c,int(pos),r,''.join(sorted([a,b])))
            if key in targets:
                seed,dx,p=targets[key]
                assert r not in found[seed]
                found[seed][r]=(dx,p,float(pni),float(pi),float(info),int(pos),key[3])
    for k,t in found.items():
        best=min(v[1] for v in t.values())
        print(k,"stronger omitted vault variants",sum(p<best for p in allvault[k].values()))
        unseen=sum(p<5e-8 for p in allvault[k].values())-sum(v[1]<5e-8 for v in t.values())
        print(k,"unmatched significant vault",unseen,"overall best",min(allvault[k],key=allvault[k].get)[1])
    return centers,found


def leaders(rows,j):
    best=min(v[j] for v in rows.values())
    return sorted(k for k,v in rows.items() if v[j]==best)


def rank(rows,j,value):
    a=sum(v[j]<value for v in rows.values())+1
    b=sum(v[j]<=value for v in rows.values())
    return str(a) if a==b else f'{a}-{b}'


def shifts(rows,j):
    best=2
    for radius in sorted({abs(v[0]) for v in rows.values()}):
        new={k:v for k,v in rows.items() if abs(v[0])==radius}
        score=min(v[j] for v in new.values())
        if score<best:
            yield radius,leaders(new,j)
            best=score


def report(centers,found):
    from phasecheck import panels, chromosome, fetch, ld
    from statistics import median
    labels={k:p.decode() for k,p,*_ in [s.split() for s in
            fetch('integrated_call_samples_v3.20130502.ALL.panel').splitlines()[1:]]}
    assert set(labels.values())==panels
    for seed,rows in found.items():
        assert rows[seed][0]==0
        print(seed,'segment',SEEDS[seed],'anchor and local minima: marker dx vault heel alternate INFO')
        names=sorted({seed}|{k for j in (1,2,3) for k in leaders(rows,j)})
        if seed=='rs2417867':
            for radius,rs in shifts(rows,2):
                print("new heel minimum",radius,*rs)
                names=sorted(set(names)|set(rs))
        for k in names:
            print(k,rows[k][0],*(f'{v:.6g}' for v in rows[k][1:5]))
        print('radius info heel_column N vault_hits heel_hits both vault_top heel_top heel_rank_of_vault_top vault_rank_of_heel_top')
        for radius,info in [(50000,0),(100000,0),(250000,0),(250000,.95)]:
            use={k:v for k,v in rows.items() if abs(v[0])<=radius and v[4]>=info}
            for j in (2,3):
                a=leaders(use,1)
                b=leaders(use,j)
                va={k for k,v in use.items() if v[1]<5e-8}
                he={k for k,v in use.items() if v[j]<5e-8}
                print(radius,info,j,len(use),len(va),len(he),len(va&he),','.join(a),','.join(b),
                      ','.join(rank(use,j,use[k][j]) for k in a),
                      ','.join(rank(use,1,use[k][1]) for k in b))
        for threshold in (1e-6,5e-8,1e-9,1e-12):
            va=[v for v in rows.values() if v[1]<threshold]
            print("threshold vault both primary both alternate",threshold,len(va),
                  *(sum(v[j]<threshold for v in va) for j in (2,3)))
        al={}
        calls=chromosome(centers[seed][0],[(rows[k][5],k) for k in names],labels,al)
        assert all(''.join(sorted(al[k]))==rows[k][6] for k in calls)
        print('LD pairs count min median max >=.8')
        for i,k in enumerate(names):
            for t in names[i+1:]:
                if k not in calls or t not in calls:
                    print(k,t,'unresolved')
                    continue
                v=[r for p in panels if (r:=ld(calls[k][p],calls[t][p])) is not None]
                print(k,t,len(v),*(f'{x:.5f}' for x in (min(v),median(v),max(v))),sum(x>=.8 for x in v))


if __name__=='__main__':
    report(*join(Path(sys.argv[1])))
