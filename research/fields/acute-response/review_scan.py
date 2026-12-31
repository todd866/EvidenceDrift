from pathlib import Path
import hashlib, re, subprocess, sys
path=Path(sys.argv[1])
assert hashlib.sha256(path.read_bytes()).hexdigest()=="17f61825b5486211959150cc0093ab53ad184424660915d303b360485359f452"
def extract(*args):
    return subprocess.check_output(["pdftotext",*args,str(path),"-"],text=True)
text=" ".join(extract("-f","26","-l","30").split()).split("Effects of interventions")[-1].split("DISCUSSION")[0]
forest=extract("-layout","-f","158","-l","187")
def triples():
    current=None
    for line in forest.splitlines():
        if re.match(r"\s*(?:Comparison \d+\.|\d+\.\d+\s+\w)",line):
            current=None
        header=re.search(r"Analysis (\d+\.\d+)\. Comparison",line)
        if header: current=header[1]
        if not current: continue
        for m in re.finditer(r"(-?\d+\.\d+)\s*\[\s*(-?\d+\.\d+)\s*,\s*(-?\d+\.\d+)\s*\]",line):
            yield current,m.groups()
rows=list(triples())
claims=list(re.finditer(r"\b(SMD|RR)\s*([−-]?\s*\d+\.\d+)[,; ]+\s*95% CI:?\s*([−-]?\s*\d+\.\d+)\s*to\s*([−-]?\s*\d+\.\d+)",text))

# Assigned from surrounding outcome, comparator, follow-up and explicit citations.
target="""1.1 19.1 1.2 1.3 1.4 1.1 1.3 1.4 1.1 1.2 1.1 1.2 1.1
2.1 2.2 2.3 3.1 3.2 3.3 4.1 4.2 4.3 5.1 5.2 5.3 5.4 6.1 6.2 7.1
8.1 8.2 8.3 9.1 9.2 9.4 9.4 9.3 9.3 10.1 10.1 10.3 10.3 10.4 10.2 10.3
11.1 11.2 11.3 12.1 12.2 13.1 13.1 13.1 13.1 13.1 13.2
14.1 21.1 14.2 14.3 14.4 15.1 15.2 16.1 16.3 16.1 16.3 16.2 16.4 17.1 17.2 18.1 18.2""".split()
assert len(target)==len(claims)==len(re.findall(r"\b(?:SMD|RR)\b",text))==73
wrong=[]
for i,(m,expected) in enumerate(zip(claims,target)):
    v=tuple(x.replace(" ","").replace("−","-") for x in m.groups()[1:])
    if (expected,v) not in rows:
        wrong.append(i)
        print(i,expected,v,sorted(set(k for k,t in rows if t==v)))
print("Matched",len(target)-len(wrong),"of",len(target))
assert wrong==[40,41,66]
