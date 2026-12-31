"""Question-level arithmetic for Jacobs et al. No participant-level estimates."""
from pathlib import Path
from hashlib import sha256
from xml.etree import ElementTree as E
from scipy.stats import t
import re,sys,subprocess
root=Path(sys.argv[1])
def check(f,h):
    p=root/f
    assert sha256(p.read_bytes()).hexdigest()==h
    return p
a=E.parse(check('jac.xml','564553d6f4a8282e9d5eccf92baf1b7be4cb364631167c7eed7428a1bbefe5c4'))
s=' '.join(''.join(a.getroot().itertext()).split())
pdf=check('jac.pdf','5975b09730df66c20d7f93c20e717e1b86965f5d751bd7e52c26137e9f60bef3')
sup=subprocess.check_output(['pdftotext','-layout',str(pdf),'-'],text=True).split('S2: Final group sizes')[1]
nums=[int(x) for x in re.findall(r'\s(\d+)\s+\d+\s+(?:N/A|\d+)\s*$',sup,re.M)]
assert len(nums)==9
b,c,w=nums[0],sum(nums[1:5]),sum(nums[5:])
assert (b,c,w)==(893,1410,710)
for x,y in [(b,c),(b,w),(c,w),(b,c+w),(b,2640),(c+w,2640)]:
    assert f't({x+y-2})' in s
print('scored',b,c,w,'omitted',1100-b,1760-c,880-w)
for r in [-.188,.129,.317]:
    assert str(abs(r)) in s
    print('hypothetical 220 independent points, fixed r',r,2*t.sf(abs(r)*(218/(1-r*r))**.5,218))
for score in ['0.357','0.384','0.299','0.356','0.262','0.397']:
    assert score in s
for label,good,bad in [('all',.384,.299),('features',.397,.262)]:
    print(label,'mix break-even',(.357-bad)/(good-bad),'two thirds',(2*good+bad)/3)
# Illustrative extension of the rubric to unscored questions at printed means.
for n,N,score in [(b,1100,.357),(c+w,2640,.356),(w,880,.299)]:
    print('range',score,score*n/N,(score*n+N-n)/N)
print('omitted assisted mean needed to tie at omitted baseline .357',(.357*2640-.356*(c+w))/(2640-c-w))
