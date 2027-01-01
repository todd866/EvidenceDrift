"""Draw the eight observation windows. Values use the finer time step."""
import sys
from restsummary import read, pairs


def label(x,y,text,size=16,weight=400,align='start',color='#17354b'):
    print(f'<text x="{x}" y="{y}" text-anchor="{align}" font-size="{size}" '
          f'font-weight="{weight}" fill="{color}">{text}</text>')


def draw(rows):
    print('<svg xmlns="http://www.w3.org/2000/svg" width="920" height="836" viewBox="0 0 920 836">')
    print('<title>Percent change in rear tensile strain after projecting the brow</title>')
    print('<rect width="920" height="836" fill="#ffffff"/><g font-family="DejaVu Sans, sans-serif">')
    label(26,37,'How the apparent benefit changes with observation time',25,700)
    label(26,69,'Rear strain change (%)',17,700)
    label(280,69,'− Lower with projection',16,700,color='#006355')
    label(536,69,'+ Higher with projection',16,700,color='#993711')
    label(26,102,'Support',15,700)
    label(176,102,'Total k',15,700,'end')
    for col in range(8):
        label(235+84*col,102,str((col+1)*50),16,700,'middle')
    for i,((scan,edge,k),v,_,_) in enumerate(pairs(rows,.05)):
        y = 154+i*29+(i//10)*48
        if i%10 == 0:
            label(26,y-11,scan,19,700)
        label(26,y+19,edge.capitalize(),15)
        label(176,y+19,str(k),15,400,'end')
        for j,c in enumerate([*v[5:],v[3]]):
            x = 235+84*j
            color = '#007363' if c<0 else '#ae3d13'
            opacity = min(.43,.045+abs(c)*.019)
            print(f'<rect x="{x-41}" y="{y}" width="82" height="27" fill="{color}" opacity="{opacity:.3f}"/>')
            label(x,y+19,f'{c:+.1f}'.replace('-','−'),15,400,'middle','#122635')
    label(26,812,'Columns show elapsed model time. Each cell compares cumulative peaks through that time.',15)
    print('</g></svg>')


if __name__ == '__main__':
    draw(read(sys.argv[1]))
