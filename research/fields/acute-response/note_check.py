"""Check reported performance and replay the public scoring logic on synthetic strings."""
import ast
import hashlib
import io
import re
from urllib.request import urlopen
import pandas as pd


def fetch(name, sha):
    url = 'https://raw.githubusercontent.com/I2C9W/LLM4Psych/b4d44406d9dfd43e90cefa7edc29ceb9737852db/'+name+'.py'
    raw = urlopen(url,timeout=30).read()
    assert hashlib.sha256(raw).hexdigest()==sha
    return ast.parse(raw)


post = fetch('postprocessing','bba45651e96d81e65df299d2352f251aa0dd8649e92750c44e4f6ca85593bd0c')
analysis = fetch('analysis','599a4b9080d4c9202213f5c7c8d0127488a1b386fd30fe5893db0754b54f60d0')
# Read literals only. No downloaded code is executed.
settings = {s.targets[0].id: s.value.value for s in post.body
            if isinstance(s,ast.Assign) and isinstance(s.targets[0],ast.Name)
            and isinstance(s.value,ast.Constant)}
assert settings['default']==settings['default_pos']=='false'
parse = next(s for s in analysis.body if isinstance(s,ast.FunctionDef) and s.name=='parse')
neg = ast.literal_eval(parse.body[0].test.comparators[0])
pos = ast.literal_eval(parse.body[0].orelse[0].test.comparators[0])
assert parse.body[0].orelse[0].orelse[0].value.value=='False'


def replay(texts):
    labels = [', '.join(re.findall(settings['pattern'],s,re.I)) or 'false' for s in texts]
    stream = io.StringIO()
    pd.DataFrame({'report':range(len(labels)),'suizidal':labels}).to_csv(stream)
    stream.seek(0)
    vals = pd.read_csv(stream)['suizidal']
    return [False if x in neg else x in pos for x in vals]


print(pd.__version__)
assert replay(['true','false','true true','unknown','yes','Januar','ja','nein']) == [
    True,False,False,False,False,True,True,False]
print('TRUE alone and in a mixed column',replay(['TRUE']),replay(['TRUE','unknown','ja']))
gt = pd.DataFrame({'report':list(range(100))})
pred = gt.iloc[:97].copy()
assert len(gt.merge(pred,on='report'))==97
assert len(gt.merge(pd.concat([pred,pred.iloc[:1]]),on='report'))==98

def metrics(tn,fp,fn,tp):
    return [(tp+tn)/(tn+fp+fn+tp),tp/(tp+fp),tp/(tp+fn),tn/(tn+fp),tn/(tn+fn),
            2*tp/(2*tp+fp+fn),(tp/(tp+fn)+tn/(tn+fp))/2]


def compatible(values,tol):
    # Enumerate all non-degenerate binary matrices up to 100 observations.
    for n in range(1,100):
        for tp in range(n+1):
            if abs(tp/n-values[2])>tol:continue
            for m in range(1,101-n):
                for tn in range(m+1):
                    if abs(tn/m-values[3])>tol:continue
                    if all(abs(a-b)<=tol for a,b in zip(metrics(tn,m-tn,n-tp,tp),values)):
                        yield tn,m-tn,n-tp,tp


print('Figure 2b',metrics(45,4,8,40))
for name,vals in [('P0',[.667,.800,.426,.898,.620,.552,.662]),
                  ('P3',[.875,.907,.830,.918,.849,.865,.874])]:
    for tol in (.001,.005):print(name,tol,list(compatible(vals,tol))[:12])
for sp in [.988,.898]:
    print('per 10000, 5 percent reference positive',500*.426,9500*(1-sp))
