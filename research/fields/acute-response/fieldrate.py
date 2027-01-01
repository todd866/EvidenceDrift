"""Europe PMC PubMed title cohorts. Python standard library."""
from urllib.parse import urlencode
from urllib.request import urlopen
import json, sys, time

filters = {'total':'','rct':' AND PUB_TYPE:"Randomized Controlled Trial"',
           'rna':' AND (TITLE:microRNA* OR TITLE:miR* OR TITLE:lncRNA* OR TITLE:"long noncoding" OR TITLE:"long non-coding")'}
def query(q):
    url='https://www.ebi.ac.uk/europepmc/webservices/rest/search?'+urlencode(dict(query=q,format='json',pageSize=1))
    for wait in (1,3,9):
        try:
            with urlopen(url,timeout=40) as r:
                return json.load(r)['hitCount']
        except OSError:
            time.sleep(wait)
    raise RuntimeError(q)

narrow=' AND (TITLE:microRNA* OR TITLE:lncRNA* OR TITLE:"long noncoding" OR TITLE:"long non-coding")'
snapshot = """
2015	cancer	total	288644	1874
2015	cancer	rct	6280	8
2015	cancer	rna	15342	934
2015	depression	total	26016	28
2015	depression	rct	1767	6
2015	depression	rna	109	2
2015	schizophrenia	total	13151	13
2015	schizophrenia	rct	666	1
2015	diabetes	total	60198	67
2015	diabetes	rct	3836	9
2015	stroke	total	33101	37
2015	stroke	rct	1882	1
2015	hypertension	total	24146	24
2015	hypertension	rct	820	1
2015	glioblastoma	total	7936	81
2015	glioblastoma	rct	105	0
2015	glioblastoma	rna	552	28
2015	asthma	total	14707	10
2015	asthma	rct	704	1
2015	arthritis	total	19382	39
2015	arthritis	rct	844	0
2015	anxiety	total	15028	6
2015	anxiety	rct	1235	2
2015	obesity	total	25437	19
2015	obesity	rct	850	2
2015	sepsis	total	9787	31
2015	sepsis	rct	179	0
2015	all	total	5768828	8658
2015	all	rct	114730	220
2015	all	rna	65156	2411
2015	cancer	narrow	8388	588
2015	all	narrow	34659	1524
2020	cancer	total	238278	1770
2020	cancer	narrow	7163	377
2020	cancer	rct	4222	29
2020	depression	total	23050	75
2020	depression	rct	1126	5
2020	all	total	4554481	13574
2020	all	narrow	28428	982
2020	all	rct	73356	407
"""
filters['narrow']=narrow
snapshot += '2020 cancer rna 13537 657\n2020 all rna 56735 1756\n'
counts={}
for row in snapshot.splitlines():
    if not row.strip():continue
    year,term,kind,n,r=row.split()
    n,r=int(n),int(r)
    if '--live' in sys.argv:
        end={'2015':'2019','2020':'2022'}[year]
        q=f'SRC:MED AND FIRST_PDATE:[{year}-01-01 TO {end}-12-31]'
        if term!='all':q+=' AND TITLE:'+term
        q+=filters[kind]
        n=query(q)
        time.sleep(.35)
        r=query(q+' AND PUB_TYPE:"Retracted Publication"')
        time.sleep(.35)
    assert 0 <= r <= n
    counts[year,term,kind]=(n,r)
    print(year,term,kind,n,r,round(10000*r/n,2),flush=True)
for y in ('2015','2020'):
    n,r=counts[y,'cancer','total']
    for kind in ('rna','narrow'):
        m,k=counts[y,'cancer',kind]
        print(y,kind,'paper %, retraction %, complement per 10k',100*m/n,100*k/r,10000*(r-k)/(n-m))
