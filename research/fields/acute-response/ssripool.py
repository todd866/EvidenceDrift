"""Aggregate log HR and SE transcribed from Sun Fig 2 and Ge Fig 3C."""
from math import exp, log, sqrt
from itertools import product

sun = [('Edstrom',1.2003,.1075),('Edstrom',1.1553,.1179),
       ('Gramatski',.1840,.1828),('Otto',.2372,.1314),
       ('Seliger',.0928,.1243),('Seliger',.1808,.1078),('Seliger',.2765,.1113),
       ('Caudill',-.4458,.2275),('Bi',-.8686,.3780),('Bi',.0353,.3820),
       ('Bi',.1057,.2287)]
ge = [('Bi',-1.1087,.4887),('Caudill',-.4308,.2147),('Gramatski',.1823,.1815),
      ('Otto',.2311,.1314),('Seliger',.2776,.1119)]
g1 = ge + [('Edstrom',1.2,.1074)]
g2 = ge + [('Edstrom',1.2644,.1746)]
# Edstrom Table 4, grade 4, adjusted non-SSRI versus no antidepressants.
repair = sun.copy()
repair[1] = ('Edstrom',log(3.54),log(4.99/2.52)/3.92)


def fit(data, method='REML'):
    def calc(t):
        w = [1/(s*s+t) for _,y,s in data]
        m = sum(a*y for a,(_,y,s) in zip(w,data))/sum(w)
        q = sum(a*(y-m)**2 for a,(_,y,s) in zip(w,data))
        return w,m,q,log(sum(w))-sum(map(log,w))+q
    w,m,q,_ = calc(0)
    if method == 'DL':
        t = max(0,(q-len(data)+1)/(sum(w)-sum(a*a for a in w)/sum(w)))
    elif method == 'common':
        t = 0
    else:
        # Minimize restricted negative log likelihood, including zero.
        grid = [0]+[2**(k/4) for k in range(-80,17)]
        i = min(range(len(grid)),key=lambda j:calc(grid[j])[3])
        assert i < len(grid)-1
        lo,hi = grid[max(i-1,0)],grid[i+1]
        for _ in range(55):
            a,b = (2*lo+hi)/3,(lo+2*hi)/3
            if calc(a)[3] < calc(b)[3]:
                hi = b
            else:
                lo = a
        t = min([0,(lo+hi)/2],key=lambda x:calc(x)[3])
    w,m,_,_ = calc(t)
    h = 1.96/sqrt(sum(w))
    return exp(m),exp(m-h),exp(m+h),t


def show(name, result):
    print(name, *(round(x,4) for x in result))


if __name__ == '__main__':
    for group in [g1,g2,g1+g2]:
        show('Ge DL',fit(group,'DL'))
    print('geometric midpoint, SE',sqrt(2.52*4),log(4/2.52)/3.92)
    for data in [sun,repair]:
        print('original' if data is sun else 'repaired')
        for method in ['common','REML']:
            show(method,fit(data,method))
            cuts = [fit(data[:i]+data[i+1:],method) for i in range(len(data))]
            print('single-row HR range and CIs excluding 1',
                  min(x[0] for x in cuts),max(x[0] for x in cuts),
                  sum(lo>1 or hi<1 for _,lo,hi,t in cuts))
            if data is sun and method == 'common':
                printed = [1.35,1.40,1.59,1.61,1.65,1.65,1.61,1.62,1.59,1.57,1.59]
                assert all(abs(x[0]-y)<.006 for x,y in zip(cuts,printed))
            for name in dict.fromkeys(r[0] for r in data):
                show('omit '+name,fit([r for r in data if r[0]!=name],method))
        groups = [[r for r in data if r[0]==n] for n in dict.fromkeys(r[0] for r in data)]
        choices = [fit(rows) for rows in product(*groups)]
        print(len(choices),'one per paper',min(choices),max(choices),
              'CIs excluding 1',sum(lo>1 or hi<1 for _,lo,hi,t in choices))
    assert abs(fit(sun)[3]-.2928)<.0001
    assert abs(fit(g1+g2,'DL')[0]-1.174)<.001
    assert abs(fit(repair)[0]-1.277)<.001
    for i in range(len(sun)):
        result = fit(sun[:i]+sun[i+1:])
        if result[1]>1 or result[2]<1:
            show('single-row exception '+str(sun[i]),result)
    # Pin the exact aggregate source artifacts used for transcription.
    from hashlib import sha256
    from urllib.request import urlopen
    for path, digest in [
        ('10940821.1/PMC10940821.1.xml','5aa3691b395e88e59ae871acf8d6a04453d7eecf810273bd7e6589e00ee7a2fa'),
        ('11582889.1/vdae181_fig3.jpg','bfd3a89896ffa65349911bed4f15af6f6c7bdeed148c5c125652da3200533574'),
        ('12224260.1/vdaf075_fig2.jpg','2ccd7301acbcb4b63babd9b818aab3e0e046fbc488eb0459619463c1d620b15b'),
        ('12224260.1/vdaf075_suppl_supplementary_appendix.docx','cd53d67aa819074e732bac4dcd9f49bb3671027bd22059669dd0bc3626c6ec03')]:
        with urlopen('https://pmc-oa-opendata.s3.amazonaws.com/PMC'+path,timeout=30) as response:
            assert sha256(response.read()).hexdigest()==digest, path
    print('Four source pins matched')
