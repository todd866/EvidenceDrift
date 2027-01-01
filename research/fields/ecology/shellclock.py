"""Known-month calibration and directional relabelling of published shell counts."""
from itertools import product
from seasons import counts,fetch,doc,ET,ZipFile,BytesIO,total,pdf,pymupdf
from shoreseason import allocations, endpoint
from functools import lru_cache


def calibration():
    raw = fetch(doc,'3257ac7426b8f336066135addd66862aa0bfb4636d223a11e99ea8c55321d934')
    with ZipFile(BytesIO(raw)) as z:
        tree = ET.fromstring(z.read('word/document.xml'))
    rows = tree.findall('.//{*}tbl')[0].findall('.//{*}tr')[1:]
    archive = fetch(pdf,"53517d991901984cb953965fb5379bfc008dc69c55d1d097f3ee3a8edb471cf3")
    with pymupdf.open(stream=archive,filetype="pdf") as pages:
        table = " ".join(pages[11].get_text().split())
    for row in rows:
        fields = ' '.join(t.text or '' for t in row.findall('.//{*}t')).split()
        assert " ".join(fields) in table
        month,year,truth,edge,_,_,_,trend,quarter,half = fields
        yield month,truth.split('/'),round(100*float(edge)),trend,quarter,half


def predict(edge,trend,boundary):
    if edge>58:
        return 'winter'
    if edge< -35 or (edge == -35 and boundary):
        return 'summer'
    return {'warming':'spring','cooling':'autumn'}[trend]


def corrections(row,allow_spring=False):
    # Table order spring, summer, autumn, winter. Each specimen moves once at most.
    p,s,a,w = row
    for i,j,k in product(range(a+1),range(w+1),range(p+1 if allow_spring else 1)):
        yield i+j+k,(p-k,s+i+k,a-i+j,w-j)


def changes(cases):
    for early,late in cases:
        for (i,e),(j,l) in product(corrections(early),corrections(late)):
            autumn = e[2]*sum(l)-l[2]*sum(e)
            winter = l[3]*sum(e)-e[3]*sum(l)
            yield i+j,autumn,winter,e,l,early,late


def pin(early,late,sadbs,transfer):
    for move in product(range(transfer+1),repeat=4):
        if sum(move)==transfer and all(x<=y for x,y in zip(move,sadbs)):
            yield total(early,move),tuple(n-k for n,k in zip(late,move))


@lru_cache(None)
def options(rows,cap,season,high):
    results = {}
    for (i,x),(j,y) in product(*(corrections(row) for row in rows)):
        share,_ = endpoint((x,y),season,cap,high)
        if i+j not in results or (share>results[i+j])==high:
            results[i+j] = share
    return results


def erase_trips(early,late,transfer,cap,season):
    def costs(a,b):
        if season==3:
            a,b=b,a
        for i,x in options(a,cap,season,False).items():
            for j,y in options(b,cap,season,True).items():
                if x<=y:
                    yield i+j
    return min(n for a,b in allocations(early,late,transfer) for n in costs(a,b))


def report():
    known = list(calibration())
    print('quarter and half correct',sum(t[0]==q for _,t,_,_,q,h in known),
          sum(t[1]==h for _,t,_,_,q,h in known))
    for boundary in (False,True):
        print('include lower tie in summer',boundary)
        print('different from printed',[(m,q,predict(x,r,boundary))
              for m,t,x,r,q,h in known if predict(x,r,boundary)!=q])
        print('quarter correct',sum(t[0]==predict(x,r,boundary) for m,t,x,r,q,h in known))
    _,rows = counts()
    for spring in (False,True):
        print('allow spring to summer',spring)
        for row in rows[:7:-1]:
            options = list(corrections(row[2:6],spring))
            print(row[2:6],'min edits to lose a season',min((n,x) for n,x in options if min(x)==0))
            print('by season',[min((n for n,x in options if x[j]==0),default=None) for j in range(4)])
            print('minimum remaining seasons',min(sum(v>0 for v in x) for n,x in options))
    early,late = total(*rows[5:7])[2:6],total(*rows[3:5])[2:6]
    for transfer in (0,2):
        options = list(changes(pin(early,late,rows[4][2:6],transfer)))
        print('transfer',transfer,'edits, signed cross products, corrected rows, starting rows')
        for label,test in [('autumn',lambda a,w:a<=0),('winter',lambda a,w:w<=0),
                           ('both',lambda a,w:a<=0 and w<=0),('reverse',lambda a,w:a<0 and w<0)]:
            print(label,min((v for v in options if test(v[1],v[2])),default=None))


    print('minimum edits to erase each trip direction separately: transfer cap autumn winter')
    a,b = tuple(r[2:6] for r in rows[6:4:-1]),tuple(r[2:6] for r in rows[4:2:-1])
    for tr,cap in product((0,2),(1,2,3,4,5,99)):
        print(tr,cap,*(erase_trips(a,b,tr,cap,j) for j in (2,3)))


if __name__ == '__main__':
    report()
