"""GSE106817 comparator audit. Python 3.11+, NumPy. Output contains aggregates only."""
from pathlib import Path
import gzip
import hashlib
import sys
import re
import numpy as np

path = Path(sys.argv[1])
assert hashlib.sha256(path.read_bytes()).hexdigest() == "58050e72ab6f8212951538e0d5590505c73831b36f66ef21d44b7254f6c39eb2"
probes = {"21-5p":"MIMAT0000076","200a-3p":"MIMAT0000682",
          "200b-3p":"MIMAT0000318","200c-3p":"MIMAT0000617"}
rows = {}
all_probes = []
with gzip.open(path, "rt") as src:
    for line in src:
        tag = line.partition("\t")[0].strip('"')
        if tag == "!Sample_title":
            codes = np.array([re.sub(r"\d+","",v.split()[-1]) for v in line.strip().replace('"','').split("\t")[1:]])
        if tag=="!Sample_description" and "_Cell" in line:
            runs = np.array([v.split("_Cell")[0] for v in line.strip().replace('"','').split("\t")[1:]])
        if tag.startswith("MIMAT"):
            all_probes.append(np.fromstring(line.partition("\t")[2],sep="\t"))
        if tag in probes.values():
            rows[tag] = np.array(line.strip().split("\t")[1:],float)
        elif tag=="!Sample_description" and "Ovarian Cancer" in line:
            disease = np.array(line.strip().replace('"','').split("\t")[1:])
        elif tag=="!Sample_characteristics_ch1" and "figo" in line:
            stages = [s.split(": ")[-1][0] for s in line.strip().replace('"','').split("\t")[1:]]
        elif tag in ("!Sample_geo_accession","ID_REF"):
            ids = line.strip().replace('"','').split("\t")[1:]
            if tag=="ID_REF":
                assert ids == samples and len(set(ids))==4046
            else:
                samples = ids
X = np.stack([rows[v] for v in probes.values()],axis=1)
assert X.shape==(4046,4) and np.isfinite(X).all()
case = disease=="Ovarian Cancer"
early = case & np.isin(stages,["1","2"])
late = case & np.isin(stages,["3","4"])
controls = [X[disease==s] for s in ("non-Cancer","Benign Ovarian Disease","Borderline Ovarian Tumor")]
assert list(map(len,controls))==[2759,29,66]
other = X[~np.isin(disease,["non-Cancer","Benign Ovarian Disease","Borderline Ovarian Tumor","Ovarian Cancer","OV_others"])]
assert len(other)==859

def auc(cases,refs):
    a = np.sort(refs,axis=0)
    return np.array([(np.searchsorted(r,c,"left").sum()+np.searchsorted(r,c,"right").sum())/
                     (2*len(c)*len(r)) for c,r in zip(cases.T,a.T)])


Z = np.array(all_probes).T
assert Z.shape==(4046,2565) and np.isfinite(Z).all()
ref = disease=="non-Cancer"
ben = disease=="Benign Ovarian Disease"
border = disease=="Borderline Ovarian Tumor"
rest = ~(ref|case|ben|border|(disease=="OV_others"))
groups = [ref,ben,border,rest]
print("shared prefixes of array descriptions", [len(set(runs[g]) & set(runs[case])) for g in groups])
for code in sorted(set(codes[ref])):
    ix = ref & (codes==code)
    print(code,ix.sum(),auc(X[case],X[ix]).round(4))
for label,g in zip(["benign","borderline"],[ben,border]):
    pairs=[]
    for run in sorted(set(runs[g])&set(runs[case])):
        a,b = X[(runs==run)&case],X[(runs==run)&g]
        pairs.extend((a[:,None,:]-b[None,:,:]).reshape(-1,4))
    print("within-prefix",label,len(pairs),np.mean((np.sign(pairs)+1)/2,axis=0))

for label,mask in [("all",case),("early",early),("late",late),("include others",case|(disease=="OV_others"))]:
    print(label,mask.sum(),np.array([auc(X[mask],r) for r in controls+[other]]).round(4))
cut = np.quantile(controls[0],.95,axis=0,method="higher")
print("cut",cut)
for group in controls+[X[case],X[early],X[late],other]:
    print(len(group),"strictly above", (group>cut).sum(axis=0),"unique", [len(np.unique(v)) for v in group.T])


# Five held-out folds assigned to entire array description prefixes.
# Fit the diagonal nearest-centroid rule with equal class priors using training data only.
rng = np.random.default_rng(106817)
_,blocks = np.unique(runs,return_inverse=True)
fold = rng.permutation(blocks.max()+1)[blocks]%5
def fit(features,positive=case):
    totals = np.zeros((4,2))
    above = np.zeros(5,int)
    for f in range(5):
        train = fold!=f
        test = ~train
        pos,neg = features[positive&train],features[ref&train]
        diff = pos.mean(0)-neg.mean(0)
        var = (pos.var(0)+neg.var(0))/2
        w = diff/np.where(var>0,var,1)
        score = features@w
        high = np.quantile(score[ref&train],.95,method="higher")
        above += [np.sum(score[test&g]>high) for g in [case]+groups]
        c = score[test&case]
        for j,g in enumerate(groups):
            r = np.sort(score[g&test])
            wins = sum(np.searchsorted(r,c,side).sum() for side in ["left","right"])/2
            totals[j] += [wins,len(c)*len(r)]
    assert (totals[:,1]>0).all()
    return totals[:,0]/totals[:,1],above
for label,features in [("review",X),("all",Z)]:
    print(label,fit(features))
    print("trained only on other cancer types and references",label,fit(features,rest))
# Each permutation supplies nested panels. No selection by outcome.
sets = {k:[] for k in (4,16,64,256,1024)}
for _ in range(40):
    order = rng.permutation(Z.shape[1])
    for k in sets:
        a,b = fit(Z[:,order[:k]])
        sets[k].append(np.r_[a,b])
for k,matrix in sets.items():
    print(k,"10/50/90",np.quantile(matrix,[.1,.5,.9],axis=0).round(3))
d = np.array(sets[1024])-np.array(sets[4])
print("paired 4 to 1024",np.sum(d[:,0]>0),np.sum(d[:,1]>0),np.sum(d[:,4]>0),np.sum(d[:,6]>0),np.sum((d[:,0]>0)&(d[:,6]>0)))

# Repeat only the two fixed feature sets with alternative grouped fold allocations.
scores = []
for seed in range(20):
    fold = np.random.default_rng(seed).permutation(blocks.max()+1)[blocks]%5
    scores.append([np.concatenate(fit(a)) for a in [X,Z]])
print("fold sensitivity min/median/max",np.quantile(scores,[0,.5,1],axis=0).round(4))

# Stratified paired bootstrap with shared case and within-group indices across markers.
rng = np.random.default_rng(106817)
def draw(a):
    return a[rng.integers(0,len(a),len(a))]
B = 2000
out = []
cases = X[case]
for _ in range(B):
    c = draw(cases)
    base,ben,border = [auc(c,draw(r)) for r in controls]
    out.append([base-ben,base-border,base,ben,border])
print("percentiles, non-cancer minus benign, minus borderline, then raw AUCs")
print(np.quantile(out,[.025,.975],axis=0).round(4))
