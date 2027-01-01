"""Klasies River under static sea levels, distances in kilometres."""
from pathlib import Path
import sys
import numpy as np
from scipy import ndimage as ndi
import rasterio
from shelfarea import R, grid, ocean
from shoreedge import segments, distance
from temarashore import paths

# Two published main-site locations in absolute south latitude, east longitude.
LOC = np.array([[34+6/60+29.17/3600,24+23/60+24.50/3600],
                [34+6/60+29.69/3600,24+23/60+25.95/3600]])
ORIGIN = np.array([33.75,24.0])


def levels(root):
    for line in (root/'spratt2016.txt').read_text(encoding='latin1').splitlines():
        if line and line[0].isdigit():
            a,h,_,lo,hi,*_ = line.split()
            if 93<=int(a)<=110:
                yield int(a),tuple(map(float,(lo,h,hi)))


def coast(z,h,s):
    # Rotate southern ocean to the left for the shared contour routine.
    for flip in (False,True):
        lines = segments(z[::-1].T,h,s[::-1],flip)[:,:,::-1].copy()
        lines[:,:,0] = (len(z)-1)*s[0]-lines[:,:,0]
        yield lines


def modern(root,s):
    with rasterio.open(root/'world.tif') as ds:
        assert tuple(ds.bounds)==(24,-36,27,-33) and ds.shape==(36000,36000)
        a = ds.read(1,window=((12000,15600),(2400,7200)))
    assert not (a==0).any()
    wet = ocean(np.where(a==80,0,1),0)
    edge = np.argwhere(wet & ~ndi.binary_erosion(wet))
    sites = (LOC-[34,24.2])*12000-.5
    print('2021 nearest connected water centre m',
          *(round(1000*np.linalg.norm((edge-p)*s/50,axis=1).min()) for p in sites))
    return wet


def terrain(root,f):
    z,_,step = grid(root,f)
    z = z[300//f:540//f,1080//f:1320//f]
    sites = (LOC-ORIGIN)*240/f-.5
    return z,np.array([step,step*np.cos(np.deg2rad(34.1))]),sites


def measure(z,h,s,sites,wet_today=None,f=1):
    direct = np.array([distance(sites*s,l) for l in coast(z,h,s)])
    wet = ocean(z,h)
    dry = z>h
    edge = dry & ndi.binary_dilation(wet)
    d,snap = paths(dry,s,sites)
    best = d[:,edge].min(1)
    assert np.isfinite(best).all()
    result = direct.min(),direct.max(),best.min(),best.max(),snap
    if wet_today is None:
        return result
    # Candidate dry ground within 1 km of a sea centre and 5 km of both starts.
    active = dry & (d.max(0)<=5) & (ndi.distance_transform_edt(~wet,sampling=s)<=1)
    y,x = np.where(active)
    step = 50*f
    r,c = y-60//f,x-48//f
    blocks = wet_today.reshape(3600//step,step,4800//step,step).sum((1,3))
    assert (r>=0).all() and (c>=0).all() and (r<blocks.shape[0]).all() and (c<blocks.shape[1]).all()
    water = blocks[r,c]
    return (*result,len(y),int((water*2>step**2).sum()),int((water==step**2).sum()),int(water.sum()))


def main(root):
    wet = modern(root,terrain(root,1)[1])
    for f in (1,2):
        z,s,sites = terrain(root,f)
        now = measure(z,0,s,sites)
        print('arcsec',15*f,'modern contour and edge route km',*np.round(now,3))
        print('age, central level, contour min max, route min max, snap, deep min max, shallow min max, cells oceanMajority oceanAll wetPixels, deep and shallow cells wetPixels')
        for age,(lo,h,hi) in levels(root):
            mid = measure(z,h,s,sites,wet,f)
            ends = [measure(z,k,s,sites,wet,f) for k in (lo,hi)]
            print(age,h,*np.round([*mid[:5],*ends[0][:2],*ends[1][:2]],3),*mid[5:],*(e[j] for e in ends for j in (5,8)))


if __name__ == '__main__':
    main(Path(sys.argv[1]))
