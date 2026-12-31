"""Printed figures from Goldberg et al. 2017, pp. 222–225. Registry checks live."""
import json
from urllib.request import urlopen
from fractions import Fraction as F
from itertools import product
from scipy.stats import fisher_exact

def outcomes(n):
    url='https://clinicaltrials.gov/api/v2/studies/NCT'+n
    data=json.load(urlopen(url,timeout=30))
    return data['resultsSection']['outcomeMeasuresModule']['outcomeMeasures']
def group(o,key):
    row,=[r for r in o if key in r['title']]
    return [int(c['value']) for c in row['denoms'][0]['counts']],row
core=outcomes('01421134')
assert group(core,'SDS')[0]==[70,69]
assert 'unrelated to the disorder' in group(core,'SDS')[1]['populationDescription']
ns,sym=group(core,'Remission')
assert ns==[108,100] and '≤ 12' in sym['title']
assert group(outcomes('01423253'),'SDS')[0]==[36]
solutions=[]
for a,b in product(range(3),repeat=2):
    tables=[]
    for n,s,f,j in [(106,53-a,41,33),(98,23-b,18,12)]:
        tables.append((j,s-j,f-j,n-s-f+j))
    if sum(r[0]+r[3] for r in tables)==159:solutions.append(tables)
assert solutions==[[(33,20,8,45),(12,11,6,69)]]
print('both, symptoms only, function only, neither',solutions)
for x,y in [(33,12),(21,10)]:
    print('risk gap, unadjusted Fisher',float(F(x,106)-F(y,98)),fisher_exact([[x,106-x],[y,98-y]])[1])
assert all((F(33-x,70)<F(12,69))==(x>=21) for x in range(34))
for n,acute,sustained in [(29,8,5),(19,1,2)]:
    print('possible overlap',max(0,acute+sustained-n),min(acute,sustained))
