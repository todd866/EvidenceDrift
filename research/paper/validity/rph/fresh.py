"""Sensitivity to size definitions and the unit of counting in CFAS Fig 2g."""
from itertools import product
from cfas import pool
from horizon import mkh

SGA = ((8,307,12,309),(4,223,9,230),(3,391,14,391),
       (29,825,33,825),(5,419,16,419))
LGA = ((9,307,10,309),(4,223,0,230),(7,391,3,391),
       (84,825,41,825),(20,419,30,419))


def limits(events,twins,singles,missing=0):
    if min(events,twins,singles,missing)<0 or events+missing>2*twins+singles:
        raise ValueError("invalid number of infants")
    return max((events+1)//2,events-twins),min(events+missing,twins+singles)


def families(complete=False):
    arms = [(29,23,416,10),(33,12,329,0),(5,20,112,2),(16,38,130,2)]
    def options(e,t,s,m):
        lo,hi=limits(e,t,s,m if complete else 0)
        return range(lo,hi+1)
    for a,b,c,d in product(*(options(*arm) for arm in arms)):
        yield SGA[:3]+((a,825,b,825),(c,419,d,419))


def assess(missing=False,omit=()):
    # Do not interpret the number of compatible configurations as probability.
    values=[]
    for rows in families(missing):
        estimate=pool(tuple(r for i,r in enumerate(rows) if i not in omit))
        pairs=sum(SGA[i][j]-rows[i][j] for i in (3,4) for j in (0,2))
        values.append((estimate[0],estimate[2],pairs,rows[3:]))
    return (len(values),min(values)[0],max(values)[0],
            max(x[1] for x in values),sum(x[1]<1 for x in values),
            None if missing else min((p,r) for _,upper,p,r in values if upper>=1))


def verify():
    from fertility import fetch
    from xml.etree import ElementTree as ET
    for key,i,table in [("PMC9206534",0,"deab279-T2"),("PMC7399608",1,"tbl4"),
                        ("PMC11778674",4,"tbl5")]:
        root=ET.fromstring(fetch(key,"xml"))
        t,=root.findall(f".//table-wrap[@id='{table}']")
        rows=[[" ".join("".join(c.itertext()).split()) for c in r]
              for r in t.findall(".//tr")]
        for label,data in [("Small",SGA),("Large",LGA)]:
            row,=[r for r in rows if r[0].startswith(label+" for gestational age")
                  and "clinically relevant" not in r[0]]
            if tuple(int(c.split()[0].split("/")[0]) for c in row[1:3])!=data[i][::2]:
                raise ValueError((key,label))
        if i==1 and "two standard deviation units" not in " ".join("".join(t.itertext()).split()):
            raise ValueError("check threshold")
        if i==4:
            for label,values in [("Twin live birth",(20,38)),("Singleton live birth",(112,130))]:
                row,=[r for r in root.findall(".//table-wrap[@id='tbl4']//tr")
                      if " ".join("".join(r[0].itertext()).split()).startswith(label)]
                if tuple(int("".join(c.itertext()).split()[0]) for c in row[1:3])!=values:
                    raise ValueError(label)


if __name__=="__main__":
    verify()
    for omit in [(),(0,),(1,),(0,1),(2,),(3,),(4,)]:
        r=tuple(row for j,row in enumerate(SGA) if j not in omit)
        print("omit",omit,pool(r)[:3],mkh(r))
    for missing in (False,True):
        for omit in [(),(1,)]:
            print(missing,omit,assess(missing,omit))
