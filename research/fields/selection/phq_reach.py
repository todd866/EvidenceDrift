"""Simon et al. 10.1176/appi.ps.20240427. Printed point estimates in percent."""
# Table 1, ordered missing, 0, 1, 2, 3
counts=[394,26253,9931,4244,2726]
for events in [[12,346,325,218,214],[16,607,477,334,306]]:
    print('total',sum(counts),sum(events))
    for k in (1,2,3):
        tp=sum(events[k+1:])
        print(k,tp,'sensitivity, PPV',tp/sum(events[1:]),tp/sum(counts[k+1:]))
# Tables 2 and 4. Settings: specialty, primary with, primary without diagnosis.
# Within each setting, columns are item 9 >=1, >=2, =3. Rows are 80/90/95.
single=[[[68,39,19],[75,43,20],[54,25,17]],
        [[64,37,17],[72,41,20],[53,28,16]]]
union=[[[[84,70,62],[77,59,47],[72,48,34]],
        [[83,53,40],[80,50,30],[74,43,23]],
        [[70,52,48],[48,26,18],[48,26,18]]],
       [[[82,70,62],[75,58,47],[69,47,34]],
        [[78,53,38],[75,48,29],[70,41,22]],
        [[71,54,46],[49,29,17],[49,29,17]]]]
ppv=[[[[5,6,7],[5,6,8],[5,6,8]],
      [[4,5,7],[4,6,7],[4,5,6]],
      [[5,9,13],[4,6,9],[4,6,10]]],
     [[[7,7,10],[7,7,12],[7,7,13]],
      [[6,10,8],[6,11,8],[5,9,7]],
      [[7,16,11],[5,11,8],[5,12,8]]]]
from itertools import product
from collections import Counter
flags=Counter()
def compare(name,key,old,new):
    flags[name,'tested']+=1
    if new<old:
        flags[name,'lower']+=1
        if new+1<old:flags[name,'disjoint']+=1
        print(name,key,old,new)
for s,r,q in product(range(3),repeat=3):
    key=(['specialty','with','without'][s],[80,90,95][r],q+1)
    for i in range(2):
        compare('sensitivity',key+(90*(i+1),),single[i][s][q],union[i][s][r][q])
    compare('PPV',key,ppv[0][s][r][q],ppv[1][s][r][q])
print(flags)
for n,a,b in [(27,54,48),(35,53,49)]:
    # Can a change in denominator alone produce the reported decline?
    print('same hits, complete denominator, full denominator',
          [(x,d,n) for d in range(1,n+1) for x in range(d+1)
           if abs(200*x-2*a*d)<=d and abs(200*x-2*b*n)<=n])
