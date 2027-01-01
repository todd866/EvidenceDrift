"""Pass fluotrace.py inputs followed by the OHSU FDA review, or fetch by default."""
from contextlib import redirect_stdout
from io import StringIO
with redirect_stdout(StringIO()):
    from fluotrace import get,arms,rows,pool,pdf
get(5,'https://digitalcollections.ohsu.edu/record/3293/files/fdadrug_22.pdf',
    'd5e4a572fd983aa2ed82aaf8cd495622e24f91f72eed5f347285141c17f09f35')
assert 'Figure 404' in ' '.join(pdf[124].get_text().split())
# Hand transcription from the pinned scans, PDF pages 83, 87-88, 90, 105 and 111.
# FDA order reversed for active doses: 20,40,60,placebo.
assert 910-164==746==381+365
assert 381-9==107+105+104+56
N=(100,103,105,48)
assert 365-9==sum(N)
# Table 4: completed, adverse only, lack of efficacy only, both, lost, decision, other.
reasons=[(62,8,20,0,3,6,1),(62,11,16,1,4,9,0),(47,27,12,3,8,6,2),(27,4,10,2,1,2,2)]
assert tuple(map(sum,reasons))==N
assert [sum(r[1:]) for r in reasons]==[38,41,58,21]
assert [r[1]+r[3] for r in reasons]==[8,12,30,6]
# Table 2 adverse-reaction total for 40 mg differs from Table 4 inclusive count.
assert sum([5,2,1,2,1,0])==11
for j,expected in [(595,[8,12,30,6]),(652,[8,12,32,6])]:
    a=arms(rows[j-1])
    assert [x[2] for x in a]==expected
    assert [(x[32],x[3]) for x in a]==list(zip(N,[38,41,58,21]))
# Table 17 endpoint n and improvement, Table 23 week-six n and improvement.
endpoint=[(97,9.78),(97,9.58),(103,7.20),(48,5.69)]
observed=[(62,13.47),(61,12.57),(46,13.11),(27,9.19)]
for (n,y),(m,x) in zip(endpoint,observed):
    print(n,m,'advantage over placebo',round(y-5.69,2),round(x-9.19,2),
          'implied remaining mean if nested',round((n*y-m*x)/(n-m),3))
print('unobserved 60 mg shift to tie 20 mg, holding 20 fixed',
      (9.78-7.20)*103/(103-46))
# B3 Figure 404, fluoxetine, printed order. Events and sample size, drug then placebo.
data=[(12,210,3,72),(10,127,15,128),(4,57,2,58),(4,32,4,29),(3,137,4,149),
      (7,148,4,158),(6,154,5,152),(1,35,4,35),(2,22,0,26),(2,47,0,43),
      (1,33,3,70),(2,31,1,30),(7,104,3,102),(9,103,1,98),(7,99,7,95),
      (3,72,4,72),(33,185,8,169),(50,308,6,48),(39,336,29,335),(9,155,5,154),
      (52,308,6,48),(15,189,4,78)]
assert list(map(sum,zip(*data)))==[278,2892,118,2149]
print('published rows',pool(data))
assert [round(x,2) for x in pool(data)[:4]]==[1.40,1.11,1.76,21.47]
others=[r for r in data if r[1:]!=(308,6,48)]
assert len(others)==20
for events in (49,50,52):
    print('one row with',events,pool(others+[(events,308,6,48)]))
# Allocate nine excluded moderate-stratum people across all four arms.
# For a lower bound on early exits, count each missing 60 mg person as staying
# and each missing 20 mg person as leaving. Reverse these for the upper bound.
for high,low in [(58,38),(30,8)]:
    bounds=[((high/(105+i)-(low+j)/(100+j)),((high+i)/(105+i)-low/(100+j)))
            for i in range(10) for j in range(10-i)]
    print(high,low,'extreme differences',min(x for x,y in bounds),max(y for x,y in bounds))
