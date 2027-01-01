"""Printed rear strain contrasts at two cumulative time windows."""
import sys
from widecompare import read, compare


def label(x,y,t,size=15,align="start",color="#19334b",weight=400):
    print(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" fill="{color}" font-weight="{weight}">{t}</text>')


def plot(path):
    results = dict(compare(read(path)))
    print('<svg xmlns="http://www.w3.org/2000/svg" width="900" height="510" viewBox="0 0 900 510">')
    print('<title>Effect of brow projection on rear strain as the model includes more bone</title>')
    print('<rect width="900" height="510" fill="#ffffff"/><g font-family="DejaVu Sans, sans-serif">')
    label(26,37,'When does more projection lower rear strain?',26,weight=700)
    label(26,66,'Change from the original shape in the same model, in percent',16)
    labels = [('strip','Brow strip'),('ends','Extend both ends'),('above','Add bone above'),
              ('below','Add bone below'),('both','Add above and below'),
              ('frame','Add all four sides'),('full','Connected skull mesh')]
    label(26,111,'Bone included',16,weight=700)
    for base,t in [(326,50),(650,200)]:
        label(base+49,111,f'Through time {t}',16,'middle',weight=700)
        for k in (-10,0,10,20):
            x = base+k*8
            print(f'<path d="M{x} 128v300" stroke="{"#8593a1" if k==0 else "#dce3e9"}"/>')
            label(x,450,str(k).replace('-','−'),14,'middle')
        for i,(name,desc) in enumerate(labels):
            y = 151+42*i
            if t==50:
                label(26,y+5,desc,15,weight=700 if i in (0,6) else 400)
            c = results[name,8,.1][4 if t==50 else 7]
            color = '#037364' if c<0 else '#ae3d13'
            dx = 8*c
            print(f'<rect x="{base+min(0,dx):.2f}" y="{y-10}" width="{abs(dx):.2f}" height="20" fill="{color}"/>')
            label(round(base+dx)+(7 if c>0 else -7),y+5,f'{c:+.1f}'.replace('-','−'),14,
                  'start' if c>0 else 'end',color,700)
    label(26,490,'Negative values mean less stretching. Time is in model units. All rows use one scan.',15)
    print('</g></svg>')


if __name__ == '__main__':
    plot(sys.argv[1])
