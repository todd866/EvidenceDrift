"""File layout alone. Inputs GSE106817, GSE113486, GSE113740, GSE137140."""
import sys, gzip, hashlib, re
from collections import Counter,defaultdict
import numpy as np
hashes=["58050e72ab6f8212951538e0d5590505c73831b36f66ef21d44b7254f6c39eb2",
        "c88fec98d3fd64cb0c8f4981be42c864c282354ee5a9f8a05b9214f7306be2b1",
        "0f13262626a9583fe12c6fb669f83c126faf182af67b286db124873bdc12106d",
        "e177b8f599763b990137576fbb1a089551f46c228087bfa01b337cd795837708"]
def read(path,index):
    with open(path,"rb") as f:
        assert hashlib.file_digest(f,"sha256").hexdigest()==hashes[index]
    with gzip.open(path,"rt") as f:
        for l in f:
            if l.startswith("!series_matrix_table_begin"):break
            k=l.partition("\t")[0]
            v=l.strip().replace('"','').split("\t")[1:]
            if index==0 and k=="!Sample_description" and "Ovarian Cancer" in v: y=v
            if index==1 and k=="!Sample_characteristics_ch1" and "disease status:" in l:
                y=[x.split(": ")[-1] for x in v]
            if index==2 and k=="!Sample_title":
                y=[x.split(" [")[0] if " [" in x else "extra" for x in v]
            if index==3 and k=="!Sample_characteristics_ch1" and "disease state:" in l:
                y=[x.split()[-1] for x in v]
            if k=="!Sample_supplementary_file" and "_Cell" in l:
                keys=[re.search(r"_(SH[A-Z0-9]+)_Cell([1-4])\.txt\.gz$",x).groups() for x in v]
    assert len(keys)==len(set(keys))==len(y)
    return keys,y
def layout(runs, labels, ks=(3, 4, 5)):
    runs = [str(r) for r in runs]
    labels = [str(y) for y in labels]
    if len(runs) != len(labels):
        raise ValueError("runs and labels must have equal length")

    n = len(runs)
    classes = sorted(set(labels))
    support = {c: 0 for c in classes}
    run_counts = defaultdict(Counter)
    for r, y in zip(runs, labels):
        support[y] += 1
        run_counts[r][y] += 1

    mixed_count = sum(len(cnt) > 1 for cnt in run_counts.values())
    pure_run_support = {c: 0 for c in classes}
    for cnt in run_counts.values():
        if len(cnt) == 1:
            pure_run_support[next(iter(cnt))] += 1

    by_k = {}
    for k in ks:
        pref_counts = defaultdict(Counter)
        for r, cnt in run_counts.items():
            pref_counts[r[:k]].update(cnt)

        correct = {c: 0 for c in classes}
        abstain = {c: 0 for c in classes}
        for r, cnt in run_counts.items():
            other = pref_counts[r[:k]] - cnt
            if not other:
                pred = None
            else:
                top = max(other.values())
                winners = [c for c, v in other.items() if v == top]
                pred = winners[0] if len(winners) == 1 else None
            for y, m in cnt.items():
                if pred is None:
                    abstain[y] += m
                elif pred == y:
                    correct[y] += m

        raw_acc = float(sum(correct.values()) / n) if n else float(np.nan)
        bal_acc = (
            float(np.mean([correct[c] / support[c] for c in classes]))
            if classes
            else float(np.nan)
        )
        ceil_raw = (
            float(sum(max(cnt.values()) for cnt in pref_counts.values()) / n)
            if n
            else float(np.nan)
        )
        ceil_bal = (
            float(
                np.sum(
                    [max(v / support[c] for c, v in cnt.items()) for cnt in pref_counts.values()]
                )
                / len(classes)
            )
            if classes
            else float(np.nan)
        )

        by_k[k] = {
            "raw_accuracy": raw_acc,
            "balanced_accuracy": bal_acc,
            "per_class_correct": correct,
            "per_class_abstain": abstain,
            "abstain_total": sum(abstain.values()),
            "within_prefix_ceiling": {
                "raw_accuracy": ceil_raw,
                "balanced_accuracy": ceil_bal,
                "n_prefixes": len(pref_counts),
            },
        }

    return {
        "n_samples": n,
        "support": support,
        "full_runs": {
            "n_runs": len(run_counts),
            "pure": mixed_count == 0,
            "mixed_count": mixed_count,
            "pure_support": pure_run_support,
        },
        "by_k": by_k,
    }

assert len(sys.argv)==5
for idx,path in enumerate(sys.argv[1:]):
    keys,y=read(path,idx)
    r=[x for x,_ in keys]
    assert all(len(x)==7 for x in r)
    result=layout(r,y)
    print(idx,len(r),len(set(y)),Counter(y).most_common(1)[0][1],
          result["full_runs"]["n_runs"],result["full_runs"]["mixed_count"])
    for k,m in result["by_k"].items():
        d=defaultdict(set)
        for x,label in zip(r,y): d[x[:k]].add(label)
        print(k,len(d),sum(len(v)>1 for v in d.values()),
              sum(m["per_class_correct"].values()),m["abstain_total"],
              round(m["raw_accuracy"],5),round(m["balanced_accuracy"],5))
        if idx==3:
            print(m["per_class_correct"],m["per_class_abstain"])
            if k==5:
                assert all(len(v)==1 for v in d.values())
                print(Counter(next(iter(v)) for v in d.values()))
                # Independent count of assessable samples in pure prefixes.
                blocks=defaultdict(set)
                for x in r: blocks[x[:k]].add(x)
                assert sum(len(blocks[x[:k]])==1 for x in r)==m["abstain_total"]
                assert sum(m["per_class_correct"].values())+m["abstain_total"]==len(r)
# Separate measurement check for the sole mixed four-character prefix.
        if idx==3 and k==4:
            mixed=[x for x,v in d.items() if len(v)>1]
            assert len(mixed)==1
            subset=np.array([x[:4]==mixed[0] for x in r])
            print("mixed",Counter(np.array(y)[subset]))
            from pathlib import Path
            src=Path(__file__).with_name("cone.py").read_bytes()
            assert hashlib.sha256(src).hexdigest()=="5c81511eb67ebe6706e6071010b83b0c40df3750a5ff9404bdc41062ff38ec17"
            scope={}
            exec(src.decode().split("z,g,s,t=read")[0],scope)
            z,labels,sex,age=scope["read"](path,hashes[3],True)
            assert [x.split()[-1] for x in labels]==y
            for mask in [subset,np.ones(len(y),bool)]:
                a=mask&(np.array(y)=="pre-operation")
                b=mask&(np.array(y)=="control")
                dif=z[a,None,:]-z[b]
                print("pre vs control",dif.shape[:2],(dif.sum(-1)>0).sum(),
                      (dif.sum(-1)==0).sum(),(dif>0).mean((0,1)))
