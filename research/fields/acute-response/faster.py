"""FASTER, Table 1, Table 5 and supplement eAppendix 4. No patient data."""
from math import erfc, sqrt
# Months, adverse confidence limits (per-protocol and ITT), clinician min and mean.
# Magnitudes in hundredths. Strict test from published rounded endpoints.
for month,pp,itt,minimum,mean in [(6,14,36,143,194),(12,17,28,20,147),(24,2,7,8,125)]:
    print(month,'mean passes',pp<mean,itt<mean,'minimum passes',pp<minimum,itt<minimum)
assert 5*1465-205-1705-2*2275 == 865
for name,full,partial,unchanged,worse in [
    ('12 end',50,12,8,2),('6 end',48,14,12,4),
    ('12 follow',42,10,10,2),('6 follow',42,11,8,1)]:
    n=full+partial+unchanged+worse
    print(name,full+partial,n,round(100*(full+partial)/n,2))
for correction in [0,.5]:
    x=sum((abs(obs-exp)-correction)**2/exp for obs,exp in
          [(30,36),(42,36),(90,84),(78,84)])
    print('dropout',correction,x,erfc(sqrt(x/2)))
print('printed statistic implies p',erfc(1))
