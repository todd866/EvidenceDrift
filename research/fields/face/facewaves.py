"""Reanalyse age-by-sex means in Perenc et al., Tables 1-12."""
import math
import sys
import pymupdf

NAMES = ('head length','head width','face height','face width','nose height','nose width')
WAVES = ('1978','1993','2003','2013')
AGES = range(4,19)
TEENS = range(16,19)
SEX = ('boys','girls')


def read(path):
    data = {}
    with pymupdf.open(path) as doc:
        for i in range(12):
            text = doc[i//2+2].get_text()
            seq = text.split('Table %d.'%(i+1))[1].split('C75',1)[1].split()
            for age in AGES:
                if int(seq[0]) != age:
                    raise ValueError('row mismatch')
                for t,col in enumerate((1,3,5,7)):
                    data[i%2,t,age,i//2] = float(seq[col].replace(',','.'))
                seq = seq[12:]
    return data


def mean(v):
    v = list(v)
    return sum(v)/len(v)


def profile(d,s,t,ages,keep=range(6)):
    return [mean(math.log(d[s,t,a,j]) for a in ages) for j in keep]


def diff(x,y):
    return [a-b for a,b in zip(x,y,strict=True)]


def center(x):
    return [a-mean(x) for a in x]


def project(x,y):
    dot = sum(a*b for a,b in zip(x,y,strict=True))
    xx,yy = [sum(a*a for a in v) for v in (x,y)]
    return dot/yy, dot**2/(xx*yy)


def compare(d,s,t,ages=TEENS,young=range(4,7),ref=0,keep=range(6)):
    def p(w,a):
        return profile(d,s,w,a,keep)
    change = diff(p(t,ages),p(0,ages))
    growth = diff(p(ref,TEENS),p(ref,young))
    return change,project(center(change),center(growth))


def report(d):
    for s,sex in enumerate(SEX):
        print(sex)
        for t in (1,2,3):
            delta,(f,r2) = compare(d,s,t)
            print(WAVES[t], 'percent changes',*(round(math.expm1(x)*100,2) for x in delta))
            print('size %+.2f%% projection %+.3f aligned %.1f%%' %
                  (100*math.expm1(mean(delta)), f, 100*r2))
        for ages in (range(4,7),range(7,10),range(10,13),range(13,16),TEENS):
            print('%d-%d %+.3f' % (ages[0],ages[-1],compare(d,s,3,ages)[1][0]))
        print('omit one',*['%+.3f'%compare(d,s,3,keep=[j for j in range(6) if j!=i])[1][0] for i in range(6)])
        print('reference waves',*['%+.3f'%compare(d,s,3,ref=t)[1][0] for t in range(4)])
        print('vs ages 10-12 %+.3f'%compare(d,s,3,young=range(10,13))[1][0])
        for age in (4,18):
            print('age',age,'1978 then 2013',[[d[s,t,age,j] for j in range(6)] for t in (0,3)])
        for k in (None,4):
            keep = [j for j in range(6) if j!=k]
            def p(t,ages):
                return center(profile(d,s,t,ages,keep))
            base = diff(p(1,TEENS),p(1,range(4,7)))
            early = diff(p(3,range(4,7)),p(0,range(4,7)))
            late = diff(p(3,TEENS),p(0,TEENS))
            print('1993 reference omit',k,'early, late, additional',
                  *['%+.3f'%project(v,base)[0] for v in (early,late,diff(late,early))])
            print('ratios moving younger (negative products)',
                  [(keep[i],keep[j]) for i in range(len(keep)) for j in range(i)
                   if (base[i]-base[j])*(late[i]-late[j])<0])


def chart(d,path):
    from pathlib import Path
    lines = ['<svg xmlns="http://www.w3.org/2000/svg" width="900" height="510" viewBox="0 0 900 510">',
             '<rect width="900" height="510" fill="#fafaf8"/>',
             '<g font-family="sans-serif" fill="#173249">']
    def label(x,y,t,z=14,color='#173249'):
        lines.append(f'<text x="{x}" y="{y}" font-size="{z}" fill="{color}">{t}</text>')
    label(32,34,'Rzeszów  ·  Same-age changes in six measurements',24)
    label(32,61,'2013/14 mean relative to 1978/79, by age')
    colors = ['#006878','#b44717']
    for i,sex in enumerate(SEX):
        label(670+95*i,61,''+sex,16,colors[i])
    for j,title in enumerate(NAMES):
        x,y = 67+286*(j//2),144+190*(j%2)
        label(x,y-51,title.capitalize(),17)
        for k in (10,5,0,-5,-10,-15,-20):
            yp = y+9-4.4*k
            label(x-37,yp+4,f'{k}%',11)
            stroke = '#81929c' if k==0 else '#d6dfe1'
            lines.append(f'<path d="M{x} {yp}h224" stroke="{stroke}"/>')
        for age in (4,8,12,16,18):
            label(x+16*(age-4)-5,y+114,age,12)
        for s in (0,1):
            points = []
            for a in AGES:
                v = 100*(d[s,3,a,j]/d[s,0,a,j]-1)
                points.append(f'{x+16*(a-4)},{y+9-4.4*v:.2f}')
            pts = ' '.join(points)
            lines.append(f'<polyline points="{pts}" stroke="{colors[s]}" stroke-width="2.4" fill="none"/>')
    label(32,476,'Horizontal axis gives age in years. Lines join separate age groups in each survey.',14)
    label(32,496,'Perenc et al. (2017), Tables 1–12. Differences in means, without adjustment for overall size.',13)
    Path(path).write_text('\n'.join(lines+['</g></svg>','']),encoding='utf-8')


if __name__ == '__main__':
    data = read(sys.argv[1])
    report(data)
    chart(data,sys.argv[2])
