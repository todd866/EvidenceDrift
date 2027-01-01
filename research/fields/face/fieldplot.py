"""Aggregate the local peak arrays into two rank curves."""
import sys
from pathlib import Path
import numpy as np
from fieldcompare import data
from fieldtail import tails


def label(x,y,t,size=15,align="start",color="#19334b",weight=400):
    print(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" fill="{color}" font-weight="{weight}">{t}</text>')


def draw(root):
    cases = [data(root,h,w) for h,w in ((.1,8),(.2,8),(.1,4),(.1,12))]
    n = len(cases[0][0])
    def pos(k):
        return 84+740*np.log(k)/np.log(n)
    print('<svg xmlns="http://www.w3.org/2000/svg" width="900" height="628" viewBox="0 0 900 628">')
    print('<title>Percentage change in average peak strain among the k highest elements in each shape</title>')
    print('<rect width="900" height="628" fill="#ffffff"/><g font-family="DejaVu Sans, sans-serif">')
    label(26,35,'How many of the highest peaks count?',26,weight=700)
    label(26,65,'Change in the average of the top k peaks after moving the brow forward',17)
    for i,(name,col) in enumerate([('Stretching','#00766a'),('Compression','#a04013')]):
        centre = 202+234*i
        label(26,centre-101,name,18,color=col,weight=700)
        for pc in [-6,-3,0,3,6]:
            y = centre-14*pc
            print(f'<path d="M84 {y}h740" stroke="{"#81919e" if pc==0 else "#dce3e9"}"/>')
            label(73,y+5,f'{pc}%'.replace('-','−'),14,'end')
        for k in (1,10,100,1000,10000,n):
            x = pos(k)
            print(f'<path d="M{x:.1f} {centre-84}v168" stroke="#dce3e9"/>')
            label(round(x),centre+104,f'{k:,}',14,'middle')
        curves = []
        for a,b in cases:
            u,v = tails(a[:,i],b[:,i])
            curves.append(100*(v/u-1))
        assert np.max(np.abs(curves))<6
        ranks = np.unique(np.rint(np.geomspace(1,n,500)).astype(int))
        def points(v,rev=False):
            return ' '.join(f'{pos(k):.1f},{centre-14*v[k-1]:.1f}' for k in (ranks[::-1] if rev else ranks))
        bounds = points(np.max(curves,axis=0))+' '+points(np.min(curves,axis=0),True)
        print(f'<polygon fill="{col}" opacity=".18" points="{bounds}"/>')
        print(f'<polyline fill="none" stroke="{col}" stroke-width="2.6" points="{points(curves[0])}"/>')
    label(454,570,'Number of elements included, k (log scale)',16,'middle',weight=700)
    label(26,608,'The line shows the main run. Shading spans four settings on the same scan.',15)
    print('</g></svg>')


if __name__ == '__main__':
    draw(Path(sys.argv[1]))
