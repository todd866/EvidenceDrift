"""Sensitivity of Klasies shore access to the unresolved nearshore profile."""
from pathlib import Path
import sys
import numpy as np
from scipy import ndimage as ndi
import rasterio
from capewalk import LOC, terrain, modern, levels, ocean, coast, distance, paths


def inputs(root):
    z,s,_ = terrain(root,1)
    wet = modern(root,s)
    # 34.0 to 34.3 S and 24.2 to 24.6 E
    z = z[60:132,48:144]
    with rasterio.open(root/'sid.tif') as ds:
        assert tuple(ds.bounds)==(15,-45,30,-30)
        ids = ds.read(1,window=((960,1032),(2208,2304)))
    with rasterio.open(root/'cop.tif') as ds:
        assert ds.shape==(3600,3600) and np.allclose(ds.xy(0,0),(24,-34))
        cop = ds.read(1,window=((0,1080),(720,2160)))
    blocks = wet.reshape(72,50,96,50).sum((1,3))
    zeros = (cop==0).reshape(72,15,96,15).sum((1,3))
    loc = (LOC-[34,24.2])*240-.5
    near = np.linalg.norm((np.indices(z.shape).transpose(1,2,0)-loc[0])*s,axis=2)<=5
    for code in np.unique(ids[near]):
        mask = near & (ids==code)
        conflict = mask & (blocks==2500) & (z>0)
        print('source, total, positive, all wet and positive, also all zero',code,
              mask.sum(),(mask&(z>0)).sum(),conflict.sum(),(conflict&(zeros==225)).sum())
    fine = ndi.map_coordinates(z,(np.indices((360,480))+.5)/5-.5,order=1,mode='nearest')
    frac = wet.reshape(360,10,480,10).mean((1,3))
    check = [near & (ids==1) & (blocks==2500) & (z< -i) & (z>= -i-20)
             for i in (0,20,40)]
    np.testing.assert_allclose(fine[2::5,2::5],z,atol=1e-10)
    return fine,frac,s/5,(loc+.5)*5-.5,check


def bridge(z,frac,depth,power):
    sea = ocean(np.where(frac>.5,0,1),0)
    # Fill only between the modern boundary and the first depth crossing
    # looking south from the last land cell in each column.
    y = np.arange(len(z))[:,None]
    last = np.where(~sea,y,-1).max(0)
    first = np.where((y>last)&(z<=-depth),y,len(z)).min(0)
    assert np.all(last>=0) and np.all(first<len(z))
    t = np.maximum(0,(y-last-.5)/(first-last-.5))
    bottom = z[first,np.arange(z.shape[1])]
    result = np.where(y>last,np.where(y<first,bottom*t**power,z),np.maximum(z,1))
    return result


def inspect(z,h,s,p,frac):
    ds = np.array([distance(p*s,l) for l in coast(z,h,s)])
    wet = ocean(z,h)
    d,_ = paths(z>h,s,p)
    cells = (z>h)&(d.max(0)<=5)&(ndi.distance_transform_edt(~wet,sampling=s)<=1)
    assert not (cells[0].any() or cells[-1].any() or cells[:,0].any() or cells[:,-1].any())
    return ds.min(),ds.max(),cells.sum(),100*frac[cells].mean() if cells.any() else -1


def main(root):
    z,frac,s,p,check = inputs(root)
    stack = dict(levels(root))
    print('depth power age level minKm maxKm cells wetPercent')
    for depth,power in [(0,1)]+[(a,b) for a in (20,40,60) for b in (.5,1,2)]:
        surface = bridge(z,frac,depth,power) if depth else z
        for band,mask in enumerate(check):
            err = (surface-z)[2::5,2::5][mask]
            if len(err):
                print('check',depth,power,20*(band+1),len(err),round(np.mean(abs(err)),3),round(np.max(abs(err)),3))
        for age in (0,100,108):
            for h in (stack[age] if age else [0]):
                lo,hi,n,f = inspect(surface,h,s,p,frac)
                print(depth,power,age,h,round(lo,4),round(hi,4),n,round(f,3),flush=True)


if __name__=='__main__':
    main(Path(sys.argv[1]))
