"""Reorient published f4 contrasts from Ferraz et al. (2023), Data 2 and 5."""
from hashlib import sha256
from pathlib import Path
import sys
import openpyxl

FILES = {'direct.xlsx':'146baceefd3c14f68d324d6726d0f941d9f9723aebf7dd09e66131a06d193c04',
         'stats.xlsx':'a1f02291988fdde8a43de9762afa0451fdd2c70ac98053deba65f66ecba2b5f0'}
LABELS = {'JabuticabeiraII ~2400BP':'E','JabuticabeiraII 111/112 ~2200BP':'M',
          'JabuticabeiraII 102 1300BP':'L','GalhetaIV 1200BP':'G'}
ORDER = ('EM','EL','ML','EG','GM','GL')

def label(name):
    return LABELS.get(str(name).replace('_',' ').strip())

def add(d,a,b,f,z,n):
    if a+b not in ORDER:
        a,b,f,z = b,a,-f,-z
    assert a+b in ORDER
    row = round(f*10**6),round(z*1000),int(n)
    assert d.setdefault(a+b,row)==row

def analyse(root):
    for name,digest in FILES.items():
        if sha256((root/name).read_bytes()).hexdigest()!=digest:
            raise ValueError('Check source version for '+name)
        sheet=openpyxl.load_workbook(root/name,read_only=True,data_only=True).worksheets[1]
        modern=name=='stats.xlsx'
        contrasts,alt={},{}
        for r in sheet.iter_rows(min_row=3,values_only=True):
            offset=10 if modern else 0
            o,t,a,b,f,z,_,_,n=r[offset:offset+9]
            if t==('Kaingang' if modern else 'Kaingang burial 100BP') and label(a) and label(b):
                assert o=='Mbuti.DG'
                add(contrasts,label(a),label(b),f,z,n)
            if modern and label(r[1]) and r[3]=='Kaingang':
                assert r[0]=='Mbuti.DG'
                key=(label(r[1]),r[2])
                assert key not in alt
                alt[key]=r[4]
        assert set(contrasts)==set(ORDER)
        print(name,'pair, f4 x million, Z, SNPs, approximate 95% limits x million')
        for k in ORDER:
            v,z,n=contrasts[k]
            h=1960*abs(v/z)
            print(k,v,z/1000,n,round(v-h),round(v+h))
        print('EM + ML - EL',contrasts['EM'][0]+contrasts['ML'][0]-contrasts['EL'][0])
        if modern:
            refs={ref for _,ref in alt}
            assert len(refs)==9 and len(alt)==36
            print('other reference comparisons, positive relative to Kaingang (Kaingang last)')
            for a in 'EMLG':
                print(a,sum(alt[a,r]>0 for r in refs))
            print('second larger than first across nine alternative references')
            for a,b in ORDER:
                print(a+b,sum(alt[b,r]>alt[a,r] for r in refs))

if __name__=='__main__':
    analyse(Path(sys.argv[1]))
