"""Local stratigraphic brackets from Delagnes et al., figures 2-3 and SOM S1/S3."""
import sys
import numpy as np
from scipy.special import ndtr
from scipy.ndimage import gaussian_filter1d

# Anonymous numeric inputs transcribed by OSL number.
# Site, dose rate, small-aliquot central dose, first mixture age, selected age, SD.
DATA = {
 '3':('AS1',2.36,126.9,51,51,4),
 '8':('SD2',2.51,143.8,42,52,5),
 '4':('AS1',2.38,174.3,54,54,10),
 '7':('SD2',2.27,126.5,56,56,5),
 '6':('SD2',2.32,125.,50,50,4),
 '5':('AS1',2.28,134.6,47,57,9),
 '19':('SD1',2.45,125.9,38,55,5),
 '10':('SD1',2.37,132.2,54,54,5),
 '11':('SD1',2.30,122.2,22,56,5),
 '18':('SD1',2.13,106.8,50,50,4),
 '17':('SD1',2.,123.4,48,63,7),
 '12':('SD1',2.20,112.5,38,55,5),
 '16a':('SD1',1.94,119.2,49,49,5),
 '16b':('SD1',2.01,123.2,31,55,5),
 '15':('SD1',1.93,124.,63,63,5),
 '14':('SD1',1.95,101.7,21,57,10),
}
T = np.arange(0,120.001,.025)


def bracket(top,bottom,shared=0):
    # Uniform prior for event age. Integrate the two order constraints
    # conditionally on a shared additive Gaussian measurement error.
    a,s = top
    b,r = bottom
    p = ndtr((T-a)/np.sqrt(s*s-shared**2))*ndtr((b-T)/np.sqrt(r*r-shared**2))
    if shared:
        p = gaussian_filter1d(p,shared/.025,mode='constant',truncate=7)
    return p/p.sum()


def order(a,b):
    # a older than b, splitting grid ties
    return a@(np.cumsum(b)-b/2)


def main(out):
    print('OSL central age by division, first mixture, selected ka')
    for key,(_,rate,dose,first,final,sd) in DATA.items():
        print(key,round(dose/rate,2),first,final,sd)
    print('16 treatment, n, mean central, first, selected, changed rows')
    for omit in ['16a','16b','neither']:
        v = np.array([[d/r,f,t] for k,(_,r,d,f,t,s) in DATA.items() if k!=omit])
        print(omit,len(v),*np.round(v.mean(0),3),sum(v[:,1]!=v[:,2]))
    print('shared SD | pair | median, 2.5/97.5%, mass 45-70 ka | SD1 older than SD2 conditional on independent sites')
    lines = []
    for shared in (0,3,4.5):
        def pair(i,j):
            return bracket(DATA[i][-2:],DATA[j][-2:],shared)
        a,b = pair('10','11'),pair('8','7')
        for label,p in [('SD1',a),('SD2',b)]:
            print(shared,label,*np.round(T[np.searchsorted(np.cumsum(p),[.5,.025,.975])],2),
                  round(p[(T>=45)&(T<=70)].sum(),5))
            lines.append((shared,label,p))
        print('order',round(order(a,b),5))
    print('outer pairs 19 and 18, 8 and 6, median and central limits, order')
    outer = [bracket(DATA[i][-2:],DATA[j][-2:]) for i,j in [('19','18'),('8','6')]]
    for p in outer:
        print(*np.round(T[np.searchsorted(np.cumsum(p),[.5,.025,.975])],2))
    print(round(order(*outer),5))
    print('order with a common SD across both sites (shift cancels)')
    for shared in (3,4.5):
        s = np.sqrt(25-shared**2)
        print(shared,round(order(bracket((54,s),(56,s)),bracket((52,s),(56,s))),5))
    print('first mixture probability of SD1 stratigraphic order, OSL10 54 +/-5, OSL11 22 +/-5')
    print(f'{ndtr((22-54)/np.sqrt(50)):.8f}')
    print('faunal fragments classified to family, remainder, total')
    print(sum([12,9,9,3]),42+22,12+9+9+3+42+22)
    plot(lines,out)


def plot(lines,out):
    import matplotlib.pyplot as plt
    fig,(ax,bx) = plt.subplots(1,2,figsize=(10,4.6))
    keys = ['19','10','11','18','17','12','16a','16b','15','14']
    for i,k in enumerate(keys):
        _,r,d,f,t,s = DATA[k]
        ax.plot([f,t],[i,i],color='#bbc1c4')
        ax.scatter(f,i,color='#c25e30',marker='x',label='First mixture' if not i else None)
        ax.scatter(t,i,facecolors='none',edgecolors='#146767',s=60,label='Selected' if not i else None)
        ax.scatter(d/r,i,marker='.',color='#334462',label='Central' if not i else None)
    ax.axhline(1.5,color='#606676',ls=':')
    ax.set(yticks=range(len(keys)),yticklabels=keys,ylabel='SD1 sample number',xlabel='Sediment age (ka)',ylim=(9.6,-.6))
    ax.set_title('Which sediments date the tools?',loc='left',weight='bold')
    ax.legend(loc='center left',frameon=False,fontsize=8)
    for shared,label,p in lines:
        if shared!=3:
            bx.plot(T,p/.025,label=f'{label}, shared SD {shared:g} ka',ls='--' if shared else '-',
                    color='#146767' if label=='SD1' else '#c25e30')
    bx.set(xlim=(38,72),xlabel='Modelled horizon age (ka)',ylabel='Density per millennium')
    bx.set_title('The two horizons overlap',loc='left',weight='bold')
    bx.legend(frameon=False,fontsize=8,loc='upper left')
    for x in (ax,bx):
        x.spines[['right','top']].set_visible(False)
    fig.tight_layout()
    fig.savefig(out,dpi=130)


if __name__=='__main__':
    main(sys.argv[1])
