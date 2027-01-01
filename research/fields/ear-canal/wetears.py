"""Crosswalk by site only. See WETEARS.md for geography, source tables and caveats."""
from collections import defaultdict
from hashlib import sha256
from pathlib import Path
import sys
import openpyxl
import numpy as np
from scipy.stats import rankdata, fisher_exact

# Table 1 in each Okumura et al. study. Affected and examined, right and skull.
EARS={
 'Enseada I':(0,20,0,22),'Forte Marechal Luz':(1,12,1,14),
 'Espinheiros II':(5,9,5,9),'Morro do Ouro':(5,31,7,37),
 'Rio Comprido':(14,24,17,31),'Armação do Sul':(2,12,2,13),
 'Tapera':(18,69,20,70),'Cabeçuda':(26,66,32,74),
 'Jabuticabeira II':(3,18,3,19),'Laranjeiras I':(1,4,1,4),
 'Laranjeiras II':(3,28,4,28),'Zé Espinho':(0,10,0,11),
 'Piaçaguera':(4,18,5,21)}
BAY=list(EARS)[:5]
CODES=[(1,8),(3,7),(2,),(4,),(5,)]
def read(root):
    paths=[root/f'diet{i}.xlsx' for i in (2,3)]
    for p,h in zip(paths,('8f37cc077bd902ccdf95a5b77713dcfb36f5ae9fb41fefb9496d02b27e813413',
                          '9290886ab76e8a2e3bed2b940efd7a64f12955072b6925c70788af0ae12b771d')):
        assert sha256(p.read_bytes()).hexdigest()==h
    groups=defaultdict(list)
    for sh,end in zip(openpyxl.load_workbook(paths[0],read_only=True,data_only=True).worksheets,(219,74)):
        for r in sh.iter_rows(min_row=2,max_row=end,values_only=True):
            if not r[0]:
                continue
            site=r[0].replace('ҫ','ç')
            if site.startswith('Rio Comprido'):
                site='Rio Comprido'
            groups[site].append([float(str(x).replace(',','.')) for x in r[8:10]])
    assert set(groups)-set(EARS)=={'Casa de Pedra','Galheta IV'}
    assert sum(map(len,groups.values()))==268
    tab=openpyxl.load_workbook(paths[1],read_only=True,data_only=True).worksheets[0]
    protein={r[1]:(r[3],r[8],r[9]) for r in tab.values if r[2]=='MarineResources'}
    return groups,protein

def rho(x,y):
    return np.corrcoef(rankdata(x),rankdata(y))[0,1]

def rates(names,i):
    return [EARS[n][i]/EARS[n][i+1] for n in names]

def run(root):
    g,protein=read(root)
    means={k:np.mean(v,axis=0) for k,v in g.items()}
    for n in EARS:
        print(n,len(g[n]),'%.3f %.3f'%tuple(means[n]),EARS[n])
    print('matched isotope rows',sum(len(g[n]) for n in EARS))
    for label,names in [('all',list(EARS)),('SC',list(EARS)[:11]),
                        ('at least five each',[n for n in EARS if min(len(g[n]),EARS[n][1],EARS[n][3])>=5]),
                        ('without Enseada or pooled Rio',[n for n in EARS if n not in ('Enseada I','Rio Comprido')]),('bay',BAY)]:
        print(label,len(names),'rho and leave-one-site range, right then skull')
        for j in (0,1):
            for i in (0,2):
                def corr(ns):
                    return rho([means[n][j] for n in ns],rates(ns,i))
                drop=[corr([n for n in names if n!=k]) for k in names]
                print('CN'[j],i,'%.3f %.3f %.3f'%(corr(names),min(drop),max(drop)))
    for n,codes in zip(BAY,CODES):
        print(n,'protein mean, Q1, Q3',[protein[k] for k in codes])
    for i in (0,2):
        a,b=[EARS[n][i:i+2] for n in ('Rio Comprido','Enseada I')]
        print('Rio vs Enseada %.7g'%fisher_exact([[x,n-x] for x,n in (a,b)]).pvalue)
    print('smaller observed ear gap and minimum protein gap with means held fixed, Rio minus Enseada ear and Enseada minus Rio protein')
    print(min(rates(['Rio Comprido'],i)[0]*100 for i in (0,2)),
          min(protein[k][0] for k in CODES[0])-protein[5][0])

if __name__=='__main__':
    run(Path(sys.argv[1]))
