"""Cross-check a southern branch date against shelf exposure in the Cape region."""
import hashlib
from pathlib import Path
import sys
import numpy as np
from scipy import ndimage as ndi
import yaml
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'ecology'))
from shelfarea import grid,ocean


def fits(root):
    paths = Path(__file__).with_name('stem-inputs.tsv').read_text().splitlines()
    result = {}
    for line in paths:
        path,digest = line.split()
        if 'merger_with_stem_migration' not in path:
            continue
        data = (root/path).read_bytes()
        if hashlib.sha256(data).hexdigest()!=digest:
            raise ValueError(path)
        doc = yaml.safe_load(data)
        south, = [d for d in doc['demes'] if d['name']=='Nama']
        if doc['time_units']!='years' or south['ancestors']!=['stem1S','stem2']:
            raise ValueError(path)
        result[path] = south['start_time']/1000
    if len(result)!=10:
        raise ValueError('fit count')
    return result


def sea(root):
    rows = (s for s in (root/'spratt2016.txt').read_text(encoding='latin1').splitlines() if s and s[0].isdigit())
    return np.loadtxt(rows,usecols=(0,1,3,4,5,7,8),max_rows=165).T


def distribution(z,w):
    # Height threshold on static relief. Cells exactly at water level are wet.
    idx = np.argsort(z.ravel())
    heights = z.ravel()[idx]
    weights = np.r_[0,np.cumsum(np.broadcast_to(w,z.shape).ravel()[idx])]
    return lambda h: weights[np.searchsorted(heights,h,side='right')]


def chronology(curve,area,dates):
    ages = np.arange(136,119,-1)
    lost = area(curve[ages])-area(curve[136])
    peak = np.argmax(np.diff(lost))
    mid = ages[np.nonzero(lost>=lost[-1]*.5)[0][0]]
    return mid,ages[peak],lost[-1],sum(t<mid for t in dates)


def main(root,models):
    dates = fits(models)
    t = np.array(list(dates.values()))
    years,*curves = sea(root)
    np.testing.assert_array_equal(years,np.arange(len(years)))
    z,w,step = grid(root)
    area = distribution(z,w)
    main = curves[0]
    print('fit ka | central metres | loss in previous 1, 5, 10 kyr (km2, negative = gain) | path')
    for name,age in dates.items():
        now,*past = np.interp([age,age+1,age+5,age+10],years,main)
        print(f'{age:.3f} {now:.2f} ',*(round(area(now)-area(h)) for h in past),name)
    print('136 to 120 ka: first half reached by ka | peak loss interval starts ka | loss km2 | fits later than half')
    for label,curve in zip(('seven','seven-low','seven-high','five','five-low','five-high'),curves):
        mid,peak,total,n = chronology(curve,area,t)
        print(label,mid,peak,round(total),n)
    print('ka height m | km2 above water | km2 lost since 136 | % of 136-120 net loss')
    for age in range(136,109,-1):
        loss = area(main[age])-area(main[136])
        print(age,main[age],round(w.sum()-area(main[age])),round(loss),round(100*loss/(area(main[120])-area(main[136])),2))
    print('midpoint checks: start end half reached by peak starts loss km2')
    for start,end in [(140,121),(136,125),(134,120),(132,119),(136,118)]:
        a = np.arange(start,end-1,-1)
        loss = area(main[a])-area(main[start])
        print(start,end,a[np.argmax(loss>=.5*loss[-1])],a[np.argmax(np.diff(loss))],round(loss[-1]))
    for h in (main[120],8):
        high = ocean(z,h)
        low = ocean(z,main[136])
        wet = (z>main[136])&high
        sampling = (step,step*np.cos(np.deg2rad(35)))
        from_shore = ndi.distance_transform_edt(~low,sampling=sampling)
        inland = ndi.binary_propagation((np.indices(z.shape)[0]==0)&(z>h),mask=z>h)
        to_land = ndi.distance_transform_edt(~inland,sampling=sampling)
        print('connected sea level',h,'lost km2, % formerly within 10 km of sea, % over 40 km from remaining mainland')
        for label,sel in [('all',w),('west',w*(np.arange(z.shape[1])<840)),('east',w*(np.arange(z.shape[1])>=840))]:
            weight = sel*wet
            print(label,round(weight.sum()),*(round(100*weight[m].sum()/weight.sum(),2) for m in (from_shore<=10,to_land>40)))


    print('clock shift kyr | fits later than half (seven) | primary lag kyr')
    for shift in (-5,0,5):
        mid,_,_,count = chronology(main,area,t+shift)
        print(shift,count,round(mid-dates['model_fits/merger_with_stem_migration.yaml']-shift,3))
    print('ka | land within 1, 5, 10 km of ocean (km2) | 5 km band below connected sea at 120 ka (km2)')
    sampling = (step,step*np.cos(np.deg2rad(35)))
    high = ocean(z,main[120])
    for age in [136,134,132,131,130,128,125,120,115,110]:
        d = ndi.distance_transform_edt(~ocean(z,main[age]),sampling=sampling)
        land = (z>main[age])*w
        print(age,*(round(land[d<=r].sum()) for r in (1,5,10)),round(land[(d<=5)&high].sum()))
    if len(sys.argv)>3:
        plot(years,main,curves[3],area,dates,sys.argv[3])


def plot(years,main,other,area,dates,path):
    import matplotlib.pyplot as plt
    fig,ax = plt.subplots(figsize=(9,4.4))
    x = np.arange(155,104,-1)
    for curve,color,label in [(main,'#176864','Seven records'),(other,'#758da5','Five records')]:
        ax.plot(x,(area(curve[x])-area(curve[136]))/1000,color=color,lw=2.3,label=label)
    ax.axvspan(132,131,color='#daa137',alpha=.38)
    ax.text(133,39,'Fastest loss\n132–131 ka',ha='right',color='#835419')
    for name,t in dates.items():
        key = name.startswith('model_fits/')
        ax.vlines(t,-8,-2,color='#ad4132' if key else '#474652',lw=3 if key else 1.4)
    ax.text(119.51,-11,'Primary fit   119.5 ka',ha='center',color='#ad4132')
    ax.text(154,-11,'Southern merger dates',color='#474652')
    ax.set(xlim=(155,105),ylim=(-13,52),ylabel='Net area lost since 136 ka (1,000 km²)',xlabel='Thousands of years ago, older to younger')
    ax.set_title('Most shelf loss precedes the primary genetic date',loc='left',weight='bold',pad=12)
    ax.legend(frameon=False,loc='upper left')
    ax.spines[['top','right']].set_visible(False)
    fig.tight_layout()
    fig.savefig(path,dpi=130)


if __name__=="__main__":
    main(*map(Path,sys.argv[1:3]))
