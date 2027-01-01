"""Paired changes from the two oblique contact grids."""
from itertools import product
from pathlib import Path
import sys
import numpy as np


def read(first, second):
    rows = {}
    for path, skip in ((first,1),(second,2)):
        for line in Path(path).read_text().splitlines()[skip:]:
            fields = line.split()
            key = 'UNC'
            if skip == 2:
                level,cut,_,*fields = fields
                key = level+'_'+cut
            a,site,width,angle,h,*v = map(float,fields)
            rows[key,a,site,width,angle,h] = np.array(v)
    return rows


def compare(rows):
    models = list(dict.fromkeys(k[0] for k in rows))
    for site,width,angle in product((38,26,51),range(3),(-15,0,15)):
        diffs = []
        for model in models:
            x,y = (rows[model,a,site,width,angle,.05] for a in (0,3))
            diffs.append(100*(y/x.clip(min=1e-12)-1))
        yield (site,width,angle), np.stack(diffs)


def report(rows):
    models = list(dict.fromkeys(k[0] for k in rows))
    print('site width angle | relative change (%) per model: peak force, rear tensile p95, front tensile max')
    print(*models)
    pairs = list(compare(rows))
    for key,v in pairs:
        print(*key,*(f'{x:+.3f}' for x in v[:,[1,7,9]].ravel()))
    for label,subset,index in [('central rear',slice(9),7),('lateral force',slice(9,None),1),
                               ('lateral front max',slice(9,None),9),('lateral front p95',slice(9,None),5)]:
        a = np.stack([r[:,index] for k,r in pairs[subset]])
        print(label,'decreases',*(a<0).sum(axis=0))
        print('all decrease, all increase, all below -1%, all above +1%',
              *[int(z.all(axis=1).sum()) for z in (a<0,a>0,a< -1,a>1)])
    print('central rear: percent change in mean and worst of three directions')
    for model in models:
        for width in range(3):
            base,project = np.array([[rows[model,a,38,width,t,.05][7]
                                      for t in (-15,0,15)] for a in (0,3)])
            print(model,width,*(f'{100*(fn(project)/fn(base)-1):+.3f}' for fn in (np.mean,np.max)))
    print('max final force, energy residual',max(x[3] for x in rows.values()),max(x[4] for x in rows.values()))
    print('max relative strain change on halving step',
          '%.7f'%max(abs(rows[k[:-1]+(.05,)][5:]/v[5:]-1).max() for k,v in rows.items() if k[-1]==.1))


if __name__ == '__main__':
    report(read('browangle.txt',sys.argv[1]))
