"""Buhais and Ghar-e Boof dates, artefact counts and eastern Gulf connectivity."""
from pathlib import Path
from hashlib import sha256
from math import erf,sqrt
import re
import sys
import pymupdf
from gulfmargin import inputs, np, ndi


def sources(root):
    for name,digest in [('buhs.pdf','92fd6e13aa9931f1a144a5e6395a6be665cc97d0f988f9e0f104de14cd796800'),
                        ('boof.pdf','967e1c3300f7d1efd05d9134ed8041dada2774dcbf7e91d4e9d5f19554f2e3d8')]:
        assert sha256((root/name).read_bytes()).hexdigest()==digest
    with pymupdf.open(root/'buhs.pdf') as doc:
        page=doc[4].get_text().split()
        dated=doc[17].get_text().split('BUHAIS -4')[1].split('BUHAIS -5')[0].split()
        assert dated[:3]==['48/48','0.31','MAM']
        ages=[tuple(map(int,v.split('±'))) for v in dated[-2:]]
        assert 'BUHAIS-4 II 132' in ' '.join(doc[16].get_text().split())
    items=np.array([list(map(int,page[page.index(k)+1:page.index(k)+9:2]))
                    for k in ['Flakes','Blades','Bladelets','Cores','Debris','Total']])
    assert np.array_equal(items[:-1].sum(0),items[-1])
    cells=page[page.index('N-D')+4:]
    tools=np.array([list(map(int,cells[i+1:i+12])) for i in range(0,48,12)])
    assert np.array_equal(tools[:,:-1].sum(1),tools[:,-1])
    with pymupdf.open(root/'boof.pdf') as doc:
        text=doc[9].get_text()
        dates=text.split('AH Va\n')[1].split('AH Vd\n')[0]
        spans=[tuple(map(int,p)) for p in re.findall(r'(\d+)–(\d+)',dates)]
        assert len(spans)==4
    return ages,items,tools,spans


def connects(z,level,a,b,diagonal=False):
    labels,_=ndi.label(z>level,ndi.generate_binary_structure(2,2 if diagonal else 1))
    return labels[a]!=0 and labels[a]==labels[b]


def cutoff(z,a,b,diagonal=False):
    # First whole metre at which no dry path remains.
    lo,hi=-150,0
    assert connects(z,lo,a,b,diagonal) and not connects(z,hi,a,b,diagonal)
    while hi-lo>1:
        mid=(lo+hi)//2
        if connects(z,mid,a,b,diagonal):
            lo=mid
        else:
            hi=mid
    return hi


def corridor(z,west,q,diag):
    # Fixed window 24-29 N, variable western edge to 59 E.
    grid=z[240:1440,(west-47)*240:12*240]
    if q!=1:
        grid=grid.reshape(1200//q,q,-1,q).mean((1,3))
    r=240//q
    a,b=(4*r,int((55.75-west)*r)),(r,(56-west)*r)
    assert min(grid[a],grid[b])>0
    return cutoff(grid,a,b,diag)


def mass(age,lo,hi):
    m,s=age
    return (erf((hi-m)/(sqrt(2)*s))-erf((lo-m)/(sqrt(2)*s)))/2


def shortcut(z,h):
    """Minimum penalty permitting a mixed route, indexed by a water budget.

    Restrict movement to a single straight north-south wet run along a grid
    column. Dijkstra from each anchor supplies the two dry legs.
    """
    from scipy.sparse import csr_matrix
    from scipy.sparse.csgraph import dijkstra
    g=z[240:1440,720:2880].reshape(300,4,540,4).mean((1,3))
    dry=g>h
    a,b=240*540+345,60*540+360
    ids=np.arange(g.size).reshape(g.shape)
    y,x=np.indices(g.shape)
    edges=[]
    for dy,dx in [(0,1),(1,-1),(1,0),(1,1)]:
        u,v=np.where(dry&(y+dy<300)&(x+dx>=0)&(x+dx<540))
        ok=dry[u+dy,v+dx]&dry[u+dy,v]&dry[u,v+dx]
        u,v=u[ok],v[ok]
        lat=29-(u+.5+dy/2)/60
        w=6371*np.pi/10800*np.hypot(dy,dx*np.cos(np.radians(lat)))
        edges.append((ids[u,v],ids[u+dy,v+dx],w))
    i,j,w=map(np.concatenate,zip(*edges))
    graph=csr_matrix((w,(i,j)),shape=(g.size,g.size))
    s,t=dijkstra(graph,directed=False,indices=[a,b])
    opts=[]
    for col in range(g.shape[1]):
        rows=np.flatnonzero(dry[:,col])
        for k in np.flatnonzero(np.diff(rows)>1):
            north,south=ids[rows[k:k+2],col]
            water=(rows[k+1]-rows[k])*6371*np.pi/10800
            walk=min(s[north]+t[south],s[south]+t[north])
            if np.isfinite(walk):
                opts.append((water,walk))
    return s[b],opts


def native(dry,res):
    import os,subprocess
    out=subprocess.run([os.environ['BUHAIS_ROUTE'],str(res)],input=dry.astype('u1').tobytes(),
                       stdout=subprocess.PIPE,check=True)
    dist,ids=out.stdout.split(b'\n')
    y,x=np.unravel_index(np.fromstring(ids,sep=' ',dtype=int),dry.shape)
    assert dry[y,x].all() and (abs(np.diff(y))<=1).all() and (abs(np.diff(x))<=1).all()
    assert dry[y[:-1],x[1:]].all() and dry[y[1:],x[:-1]].all()
    lat=29-(y+.5)/res
    lon=50+(x+.5)/res
    length=np.hypot(np.diff(lat),np.diff(lon)*np.cos(np.radians((lat[1:]+lat[:-1])/2))).sum()
    assert abs(length*6371*np.pi/180-float(dist))<1e-6
    return float(dist),lat,lon


def maps(z,levels,target):
    import matplotlib.pyplot as plt
    from matplotlib.colors import ListedColormap
    grid=z[240:1440,3*240:12*240]
    fig,axes=plt.subplots(2,2,figsize=(11,7))
    fig.patch.set_facecolor('#fcfaf5')
    fig.subplots_adjust(left=.06,right=.97,bottom=.14,top=.855,hspace=.22,wspace=.1)
    for ax,(age,k) in zip(axes.flat,[(60,1),(60,3),(59,1),(59,3)]):
        h=levels[age][k]
        d,y,x=native(grid>h,240)
        print('native',age,h,'%.1f %.2f'%(d,min(x)))
        mask=np.select([grid<=h,grid<=0,grid<500],[0,1,2],default=3)
        ax.imshow(mask,extent=(50,59,24,29),cmap=ListedColormap(['#35647a','#f0ce84','#e6e1d1','#b5bca3']),
                  interpolation='nearest',aspect=1.1)
        ax.plot(x,y,color='#982e30',lw=2)
        ax.scatter(x[[0,-1]],y[[0,-1]],s=37,color='#982e30',edgecolors='white',zorder=3)
        ax.set_title(f'{age} ka    /    {7 if k==1 else 5} records    /    {h:.1f} m    /    {d:.0f} km',loc='left',size=11)
        ax.tick_params(length=0,labelsize=8)
        for edge in ax.spines.values():
            edge.set_visible(False)
    fig.text(.06,.935,'How far west would a dry crossing take you?',fontsize=20,weight='bold',color='#173a47')
    fig.text(.06,.07,'Gold is exposed low ground. Blue includes every cell at or below the threshold. Lines join regional anchors, not excavations.',size=10)
    fig.text(.06,.033,'Modern relief at 15 arc seconds. Latitude °N and longitude °E. These paths ignore rivers, slopes and water supplies.',size=10)
    fig.savefig(target,dpi=130)
    plt.close(fig)


def fine(z,h,res):
    import os,subprocess
    from gulfmargin import ocean
    q=240//res
    grid=z if q==1 else z.reshape(2160//q,q,3120//q,q).mean((1,3))
    sea=ocean(grid,h,(6*res,12*res))
    sub=np.s_[res:6*res,3*res:12*res]
    dry=grid[sub]>h
    def from_side(side):
        data=subprocess.run([os.environ['BUHAIS_ROUTE'],str(res),side],
                            input=dry.astype('u1').tobytes(),stdout=subprocess.PIPE,check=True)
        return np.frombuffer(data.stdout,dtype=np.float64).reshape(dry.shape)
    s,t=from_side('south'),from_side('north')
    base=s[res,6*res]
    opts=[]
    for col in range(dry.shape[1]):
        rows=np.flatnonzero(dry[:,col])
        for i in np.flatnonzero(np.diff(rows)>1):
            u,v=rows[i:i+2]
            if not sea[sub][u+1:v,col].all():
                continue
            water=(v-u)*6371*np.pi/(180*res)
            walk=min(s[u,col]+t[v,col],s[v,col]+t[u,col])
            if np.isfinite(walk):
                opts.append((water,walk))
    return base,opts


def report(root,target):
    ages,items,tools,spans=sources(root)
    print('Boof Va to Vc reported ranges',spans)
    lo=min(i for i,j in spans)
    hi=max(j for i,j in spans)
    for age in ages:
        print('age, normal weight in Boof envelope, hub interval',age,
              '%.8f %.8f'%(mass(age,lo,hi),mass(age,45,70)))
    print('layer, blades plus bladelets among three products, notches among tools, cores')
    for i,name in enumerate(['I','Ia','II','III']):
        print(name,items[1:3,i].sum(),items[:3,i].sum(),tools[i,7],tools[i,-1],items[3,i])
    z,levels=inputs(root)
    maps(z,levels,target)
    print('age, seven and five record levels with shortest dry km')
    for t in range(63,50,-1):
        output=[]
        for k in (1,3):
            h=levels[t][k]
            dry,opts=shortcut(z,h)
            output.append('%.2f %.1f'%(h,dry))
        print(t,*output)
    print('one wet leg at cost five per km, 1 minute grid: age, series, dry, budget, wet, walk, saving')
    for t in (60,59,55):
        for k in (1,3):
            dry,opts=shortcut(z,levels[t][k])
            for budget in (10,25,50):
                cost,wet,walk=min([(dry,0,dry)]+[(5*w+d,w,d) for w,d in opts if w<=budget])
                print(t,7 if k==1 else 5,'%.1f %d %.1f %.1f %.1f'%(dry,budget,wet,walk,dry-cost))
    print('marine only: age, series, grid per degree, dry, budget, wet, walk, saving')
    for t in (60,59,55):
        for k in (1,3):
            for res in (60,240):
                dry,opts=fine(z,levels[t][k],res)
                if res==60:
                    assert abs(dry-shortcut(z,levels[t][k])[0])<1e-6
                for budget in (10,25,50):
                    cost,wet,walk=min([(dry,0,dry)]+[(5*w+d,w,d) for w,d in opts if w<=budget])
                    print(t,7 if k==1 else 5,res,'%.1f %d %.1f %.1f %.1f'%(dry,budget,wet,walk,dry-cost))
    print('western edge | integer closure at 15s sides, 15s corners, 1 minute, 5 minutes')
    print('counts of passable dates guaranteed / possible at 15s sides for 51-63 ka')
    for west in (55,54,53,52,51,50):
        cuts=[corridor(z,west,q,d) for q,d in [(1,False),(1,True),(4,False),(20,False)]]
        h=cuts[0]
        window=[levels[t] for t in range(lo,hi+1)]
        print(west,*cuts)
        for label,k in [('lower',0),('central',1),('upper',2),('long',3)]:
            v=[x[k] for x in window]
            print(label,sum(y<=h-1 for y in v),sum(y<h for y in v))
        if west in (55,53,51):
            for t in [59,60,55,51]:
                v=levels[t][1]
                print('age, level, direct check',t,v,bool(connects(z[240:1440,(west-47)*240:12*240],
                    v,(960,int((55.75-west)*240)),(240,(56-west)*240))))


if __name__=='__main__':
    report(Path(sys.argv[1]),sys.argv[2])
