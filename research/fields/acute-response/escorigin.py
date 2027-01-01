"""Remission lineage. Run alongside escseven.py and its dependencies, with PyMuPDF."""
from contextlib import redirect_stdout
from io import StringIO
from xml.etree import ElementTree as ET
import json
with redirect_stdout(StringIO()):
    from escseven import r,m,raw,pin,compatible,fixed,pool,short
    from esc4111 import ssri

def words(data):
    return ' '.join(' '.join(ET.fromstring(data).itertext()).split())
old=words(pin('PMC4164382.1','PMC4164382.1/PMC4164382.1.xml',
              '80e84d1b5985efb0e456ebce686d653ae8fdd788b521323ef9cc1768ad7d954e'))
assert '7 or less on the 17-item HAM-D' in old and '12 or less on the MADRS' in old
assert 'less than 7 on the 17-item HAM-D' in words(raw) and 'less than 12 on the MADRS' in words(raw)
assert 'remission rates were imputed' in old and 'remission rate was imputed using continuous outcomes' in old
assert 'Remission: a score equal or less than 12 on MADRS' in old
for num,path,digest in [
    (23,'aa2cbe0c61c4','4b4b13719432321e9c5a4b757c9cf7cb876e30cf08a3cacd0884e8416ad702e4'),
    (25,'631fa7347ce9','3c107723698eb4f2c4245715b3e3ed7768b63222fa5f634dd152ff1f8126952e'),
    (26,'83e1baa2ef95','5b23ab2259b868ddc245183545fb0c3237051a15136427ef2f8207a00fbf0b03'),
    (98,'2b6aefc0fc99','4f818d9b1925807e9b4fcc0449b70f9b2ec3f26e2be8f575cdba780c316b9fb8'),
    (99,'cf8621d5a77a','f70a005c114adf0eb70f4ce83c3036a49ac5c2aa410f7f6d585086d5f7dd34c5')]:
    name=f't00{num}.jpg'
    pin(name,f'https://cdn.ncbi.nlm.nih.gov/pmc/blobs/68fc/4164382/{path}/emss-57800-{name}',digest)

# Manually read 2009 analyses 4.1 and 4.2. Each pair is failures then total.
legacy=[
('Burke',175,252,93,127),('Colonna',84,175,104,182),('Lepola',78,156,98,161),
('Moore',65,142,90,152),('SCT',90,129,89,128),('Yevtushenko',12,109,55,110),
('Kasper',106,174,114,164),('Kennedy',54,102,55,103),('Mao',59,123,55,117),
('Baldwin',73,166,62,159),('Boulenger',89,232,113,227),('Alexopoulos',88,136,82,138),
('Ventura',47,107,46,108),('926',93,149,79,138),('927',73,138,87,141),
('SCT35',103,138,104,138),('Khan',80,140,90,138),('Nierenberg',189,274,176,273),
('Wade',85,144,99,151),('Bielski',61,101,65,101),('Montgomery',46,148,46,145)]
assert legacy==[t for t in ssri if t[0]!='Ou']+m[:8]
def total(data):
    return sum(n+j for _,a,n,b,j in data)
print('overlap',total(legacy),total(ssri+m))
# 34.1 and 34.2 omissions. Keep Yevtushenko as printed in 2023 throughout.
for data,omit,fn in [(ssri,{'Burke','Kennedy','SCT','Alexopoulos'},pool),
                     (m,{'SCT35'},fixed),(m,{'SCT35','Wade'},fixed)]:
    keep=[t for t in data if t[0] not in omit]
    print(sorted(omit),total(data)-total(keep),short(fn(data)[:3],5),short(fn(keep)[:3],5))

trial=json.loads(pin('NCT00406640.json','https://clinicaltrials.gov/api/v2/studies/NCT00406640',
                     'a30a6e16f13993df73bcf3b83aaac9beadc9e1f35ee7fcae2c43157ca4a5df68'))
result=trial['resultsSection']
flow=result['participantFlowModule']['periods'][0]['milestones'][0]
assert flow['type']=='STARTED' and [x['numSubjects'] for x in flow['achievements']]==['296','299']
out=result['outcomeMeasuresModule']['outcomeMeasures']
assert '≤ 7' in out[2]['description']
for idx,data,loc,vals in [(1,r,10,[643,734]),(2,m,8,[379,481])]:
    t=out[idx]
    assert t['timeFrame']=='8 weeks' and '≥18' in t['populationDescription']
    assert [x['title'].split()[0] for x in t['groups']]==['Desvenlafaxine','Escitalopram']
    assert [x['value'] for x in t['denoms'][0]['counts']]==['224','237']
    cells=t['classes'][0]['categories'][0]['measurements']
    assert [x['groupId'] for x in cells]==['OG000','OG001']
    assert [round(float(x['value'])*10) for x in cells]==vals
    (d,),(e,)=compatible(224,vals[0]),compatible(237,vals[1])
    sub=('Soares',237-e,237,224-d,224)
    assert data[loc][0]=='Soares'
    print(t['title'],sub,t['analyses'][0]['pValue'])
    for row in [data[loc],sub]:
        print(row,short(fixed([row]),5),short(fixed(data[:loc]+[row]+data[loc+1:]),5))
for data in [r,m]:
    print('omit Soares',short(fixed([t for t in data if t[0]!='Soares']),5))
