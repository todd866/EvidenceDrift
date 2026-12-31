"""Version and denominator checks for WHO letrozole versus metformin."""
import csv
import hashlib
import re
import subprocess
import sys
import urllib.request
from decimal import Decimal, ROUND_HALF_UP
from pathlib import Path
from xml.etree import ElementTree as ET

FILES = {
    'owang.pdf': ('https://digital.library.adelaide.edu.au/server/api/core/bitstreams/d6d38119-5e76-4c68-84f6-b26c2df85bcc/content',
        '10fb8208d4e9a0e404f719a385115b04a41d7a9813ace6089129bcb90b7f5d83'),
    'irisguide.pdf': ('https://iris.who.int/server/api/core/bitstreams/0b4b00be-9412-4d73-a3a9-1fb00874fdb6/content',
        'e146b714c0a394a860c25674f07aebcc7f84137042ff65f619e2d37484165e28'),
    'irisD.pdf': ('https://iris.who.int/server/api/core/bitstreams/0ff8e20c-0f91-4eb0-8869-cd47b0d73ee8/content',
        '27db17ecdb9fec09565a7ad40873bdc4724ded3cf5c00adc008da407058f9066'),
    'wang.xml': ('https://www.ebi.ac.uk/europepmc/webservices/rest/PMC5421445/fullTextXML',
        '73846bde8600f78cb18cfda675eecf75219138e040e74061033a5f3b7a37482f'),
    'wangapp.pdf': ('https://pmc-oa-opendata.s3.amazonaws.com/PMC5421445.1/wanr035343.ww.pdf',
        'a23a22496b2fe70ce61518aa7071ab5d704c43489f954523c7f6d39b23022acb'),
}
# Manual MF vs LET transcription of the three forest plots, in hundredths.
PLOTS = [('live_birth',34,12,(54,29,98),200,23),
         ('miscarriage',38,16,(77,32,184),60,25),
         ('multiple_pregnancy',40,18,(45,9,214),20,18)]


def check(ok, message):
    if not ok:
        raise ValueError(message)


def source(root,name):
    url,digest = FILES[name]
    f = root/name
    data = f.read_bytes() if f.exists() else urllib.request.urlopen(url,timeout=90).read()
    check(hashlib.sha256(data).hexdigest()==digest,name+' changed')
    if not f.exists():
        f.write_bytes(data)
    return f


def pages(f):
    raw=subprocess.run(['pdftotext','-layout',str(f),'-'],capture_output=True,check=True)
    return ['']+[' '.join(p.split()) for p in raw.stdout.decode().split('\f')]


def invert(triple):
    est,lo,hi = triple
    check(0<lo<=est<=hi,'invalid interval')
    return tuple(int((Decimal(10000)/v).to_integral_value(rounding=ROUND_HALF_UP))
                 for v in (est,hi,lo))


def difference(baseline,odds):
    check(0<baseline<1000 and odds>0,'invalid risk')
    treated=1000*baseline*odds/(100*(1000-baseline)+baseline*odds)
    return round(treated-baseline,2)


def run(root):
    raw=subprocess.check_output(['pdftotext','-raw',str(source(root,'owang.pdf')),'-'])
    oldtext=''.join(raw.decode().split()).replace('-','')
    for term in ('57trialsreportingon8082women','23randomisedcontrolledtrialswith4206women',
                 '0.54;0.29to0.98','included27randomisedcontrolledtrials',
                 'Twentytrialsassessedtheoutcomemultiplepregnancy'):
        check(term in oldtext,'original paper mismatch '+term)
    guide=pages(source(root,'irisguide.pdf'))
    annex=pages(source(root,'irisD.pdf'))
    plots=pages(source(root,'wangapp.pdf'))
    article=' '.join(''.join(ET.parse(source(root,'wang.xml')).getroot().itertext()).split())
    for phrase in ('second version','54 trials reporting on 7173 women',
                   '23 randomised controlled trials with 4206 women',
                   'included 25 randomised controlled trials','Eighteen trials assessed the outcome multiple pregnancy'):
        check(phrase in article,phrase)
    check('80, 83, 84' in guide[29] and 'hoad007' in guide[34] and
          'affordable (30, 31)' in guide[159] and 'hoad007' in guide[161],'cost trail')
    for doc in (guide,annex):
        check(not re.search(r'(?<!\d)18[ ,.]?59[23](?!\d)',' '.join(doc)),'review cost mention')
    table=annex[12]+' '+annex[13]
    check(table.count('8082')==table.count('57 RCTs')==3,'annex denominator')
    old=re.findall(r'Wang 2017: OR (\d+\.\d+) \((\d+\.\d+), (\d+\.\d+)\)',table)
    check(len(old)==3,'annex footnotes')
    w=csv.writer(sys.stdout,lineterminator='\n')
    w.writerow('endpoint network_trials annex_trials baseline_per_1000 guide_or guide_low guide_high annex_or annex_low annex_high guide_delta guide_low_delta guide_high_delta annex_delta annex_low_delta annex_high_delta'.split())
    for (name,page,appendix,triple,base,n),foot in zip(PLOTS,old,strict=True):
        check(f'Appendix {appendix} ' in plots[page],'wrong plot')
        a=invert(tuple(int(Decimal(v)*100) for v in foot))
        g=invert(triple)
        gs,gl,gh=[f'{v/100:.2f}' for v in g]
        check(f'OR: {gs}; 95% CI: {gl}–{gh}' in guide[146],'guide mismatch '+name)
        check(f'OR {a[0]/100:.2f}' in table and f'{base} per 1,000' in table,'annex mismatch')
        w.writerow([name,n,57,base,*(v/100 for v in g+a),*(difference(base,v) for v in g+a)])


if __name__=='__main__':
    run(Path(sys.argv[1]))
