"""Re-pool released trial effects. Keep the pooled 309/317 journal report intact."""
import hashlib, math, openpyxl
from pathlib import Path

def dl(data):
    w=[1/s**2 for g,s in data]
    mu=sum(a*g for a,(g,s) in zip(w,data))/sum(w)
    q=sum(a*(g-mu)**2 for a,(g,s) in zip(w,data))
    t=max(0,(q-len(w)+1)/(sum(w)-sum(a*a for a in w)/sum(w)))
    weights=[1/(s*s+t) for g,s in data]
    g=sum(a*g for a,(g,s) in zip(weights,data))/sum(weights)
    half=1.96/math.sqrt(sum(weights))
    return g,g-half,g+half,t

def extract(sheet):
    is_fda=sheet.title.startswith("FDA")
    result={}
    for r in list(sheet.values)[1:]:
        drug=r[0].strip().lower()[:3]
        code=str(r[1]).replace(" ","").split("_")[0]
        key=drug,code
        assert key not in result
        g,se=r[6:8] if is_fda else r[2:4]
        if g is None:
            assert se is None
            continue
        assert se>0
        result[key]=(g,se)
    return result

def show(name,data):
    x=dl(list(data.values()))
    print(name,len(data),*(round(a,5) for a in x))
    return x[0]

if __name__=="__main__":
    src=Path("turner.xlsx")
    assert hashlib.sha256(src.read_bytes()).hexdigest()=="1870eef01893ca6386caeed73b05c61a4d200f48cb5049c999d3f6b850680c97"
    f,j,fn,jn=map(extract,openpyxl.load_workbook(src,read_only=True,data_only=True))
    represented=(set(j)-{("des","309&317")})|{("des","309"),("des","317")}
    assert represented<=set(f) and len(represented)==24 and len(f)==29 and len(j)==23
    assert set(fn)==set(jn) and len(fn)==12
    print("source k g low high tau_squared")
    a=show("broad_FDA",f)
    b=show("broad_FDA_represented",{k:f[k] for k in f if k in represented})
    c=show("broad_journal",j)
    print("descriptive shifts from coverage and remaining differences",round(b-a,5),round(c-b,5))
    common=set(f)&set(j)
    for name,source in [("FDA",f),("journal",j)]:
        show("one_to_one_"+name,{k:source[k] for k in sorted(common)})
    show("narrow_FDA",fn)
    show("narrow_journal",jn)
