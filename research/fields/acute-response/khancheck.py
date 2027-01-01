"""Khan 2007, week eight. Optional inputs as in nicebridge.py plus PMDA PDF."""
from contextlib import redirect_stdout
from io import StringIO
from hashlib import sha256
from math import exp, log, sqrt
from pathlib import Path
from subprocess import check_output
from sys import argv
with redirect_stdout(StringIO()):
    from nicebridge import data, rows, load_workbook, BytesIO

url = 'https://www.pmda.go.jp/drugs/2011/P201100076/79000500_22300AMX00517_K136_1.pdf'
pdf = Path(argv[4]).read_bytes() if len(argv)>4 else check_output(['curl','-fsSL',url])
assert sha256(pdf).hexdigest() == '7b047d8654ed39a364068db4dbe9e67c251f52290cb3e748933836e08198804a'
# Hand transcription, PDF pages 45, 47 and 48. Escitalopram first.
mad = (82,110,62,91)
locf = (93,136,66,126)
ham = (73,110,58,91)
hlocf = (83,136,63,125)
assert [round(100*x/n,1) for a,n1,c,n2 in (mad,locf,ham,hlocf)
        for x,n in ((a,n1),(c,n2))] == [74.5,68.1,68.4,52.4,66.4,63.7,61.0,50.4]
r = list(load_workbook(BytesIO(data), read_only=True, data_only=True)["Primary endpoint outcomes"].values)[332]
g,h = rows[339],rows[340]
assert 'Khan' in r[0] and 'SCT-MD-23' in g[0] == h[0]
assert (r[6].lower(),r[40].lower()) == (g[2],h[2]) == ('escitalopram','duloxetine')
assert (r[38],r[72]) == (g[3],h[3]) == (140,138)
nice = (r[16],r[37],r[50],r[71])
assert nice == (83,110,62,91)
assert (r[12],r[46],r[9],r[43]) == (54,46,30,47)
assert (g[4],h[4],g[6],h[6],g[11],h[11]) == (61,52,41,35,21,46)
def compare(label,a,n,c,m):
    rr = (a/n)/(c/m)
    d = 1.96*sqrt(1/a-1/n+1/c-1/m)
    print(label,a,n,c,m,'RD pp %.2f RR %.3f [%.3f, %.3f]' %
          (100*(a/n-c/m),rr,exp(log(rr)-d),exp(log(rr)+d)))
for label,t in [('MADRS OC',mad),('MADRS LOCF',locf),('HAMD24 OC',ham),
                ('HAMD24 LOCF',hlocf),('NICE',nice)]:
    compare(label,*t)
    compare(label+' / randomised',t[0],140,t[2],138)
compare('GRISELDA / randomised',g[4],140,h[4],138)
p,s = mad[0]/mad[1],mad[2]/mad[3]
q,t = mad[1]/140,mad[3]/138
parts = ((p-s)*(q+t)/2,(q-t)*(p+s)/2)
assert abs(sum(parts)-(82/140-62/138)) < 1e-12
print('response, observation (pp)',*(round(100*v,3) for v in parts))
print('bounds (pp)',100*(82/140-(62+47)/138),100*((82+30)/140-62/138))
