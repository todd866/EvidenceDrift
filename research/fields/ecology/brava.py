"""Reconcile shell measures in the archived supplement to 10.1126/science.aaz7943."""
from fractions import Fraction as Q
import hashlib
from pathlib import Path
import subprocess
import sys
import pymupdf

URL = "https://diposit.ub.edu/server/api/core/bitstreams/ae04af50-00bd-43a3-8348-95fcfeacf247/content"
SHA = "77694c48c3b437b9363067297e26f8499d81e07b9267a362692fc9bae64ddc20"
UNITS = ("IH2-IH3", "IH4", "IH6", "IH8", "IL3", "IB2", "MC5")
PHASES = {"FB2": (6,), "FB3": (4,5), "FB4": (0,1,2,3)}


def read(path=None):
    raw = Path(path).read_bytes() if path else subprocess.check_output(
        ["curl","-fsSL","--retry","2","--max-time","120",URL])
    assert hashlib.sha256(raw).hexdigest() == SHA
    with pymupdf.open(stream=raw,filetype="pdf") as doc:
        return {k:" ".join(doc[k-1].get_text().split()) for k in
                (36,153,154,158,159,160,161,164,171,173)}


def bulk(page):
    # Table S21, three sieve fractions followed by combined sample.
    cells = page.split("Figueira Brava ")[1:29]
    assert len(cells) == 28
    rows = []
    for j,u in enumerate(UNITS):
        fields = [c.split()[:10] for c in cells[j::7]]
        assert all(r[0] == u for r in fields)
        weight = Q(fields[-1][1])
        shell = [Q(r[8]) for r in fields]
        assert sum(shell[:3]) == shell[-1]
        assert sum(Q(r[1]) for r in fields[:3]) == weight
        rows.append((weight, (shell[-1],sum(shell[:2]),shell[0],shell[1]), Q(fields[-1][4])))
    return rows


def density(rows, ids, rho=1450):
    denominator = sum(rows[i][0] for i in ids)
    return [rho*sum(rows[i][1][j] for i in ids)/denominator for j in range(4)]


def mass_ratio(rows, ids):
    return sum(rows[i][1][0] for i in ids)/sum(rows[i][2] for i in ids)


def totals(page):
    values = page.rsplit(" TOTAL ",1)[1].split()
    return [int(x) for x in values[:6]]


def fmt(values):
    return " ".join(f"{float(x):.3f}" for x in values)


def run(p):
    assert "average density of 1.45" in p[36]
    assert "therefore, relates to Phase FB3" in p[153]
    assert "750 1500 2000" in p[158]
    rows = bulk(p[159])
    print("S21 pooled vs S42 printed kg/m3 >1 >2 >4 2-4")
    for name,ids in PHASES.items():
        tab = p[173].split(name+" MIS ")[1].split()
        published = [Q(x) for x in tab[6:10]]
        values = density(rows,ids)
        print(name,fmt(values),"printed",fmt(published))
        print("implied total sample grams by fraction",
              fmt([1450*sum(rows[i][1][j] for i in ids)/published[j] for j in range(4)]))
        assert values[0] >= values[1] == sum(values[2:])
    for name,ids in (("FB3 IL3 only",(4,)),("FB4 minimum", (3,))):
        print(name,fmt(density(rows,ids)))
    print("FB4 omit one >1")
    print(fmt(density(rows, [i for i in range(4) if i!=k])[0] for k in range(4)))
    for j in (0,1,2):
        worst4 = min(density(rows,(i,),1442)[j] for i in range(4))
        best3 = max(density(rows,(i,),1682)[j] for i in (4,5))
        print("lowest FB4 vs highest FB3 under sand density stress",j,fmt([worst4,best3,worst4/best3]))
    pool = lambda name: density(rows,PHASES[name])[0]
    print("FB4/FB3 >1 and share removed to tie",fmt([pool("FB4")/pool("FB3"),1-pool("FB3")/pool("FB4")]))
    print("S21 sample g, shell g, stone g, shell/stone mass")
    for name,ids in list(PHASES.items())+[("FB3 IL3",(4,)),("FB3 IB2",(5,))]:
        print(name,fmt([sum(rows[i][0] for i in ids),sum(rows[i][1][0] for i in ids),
                        sum(rows[i][2] for i in ids),mass_ratio(rows,ids)]))
    print("FB4 omit one shell/stone mass",
          fmt(mass_ratio(rows,[i for i in range(4) if i!=k]) for k in range(4)))
    tools = [int(x.split(" Phase ")[0].split()[-2]) for x in p[171].split(" TOTAL ")[2:5]]
    tools.append(int(p[171].split(" TOTAL ")[-1].split()[-3]))
    assert tools == [497,385,205,247]
    spits = [int(p[160].split(f"A{i} ")[1].split()[1]) for i in range(49,54)]
    assert spits == [187,290,121,100,88]
    # S13 derives volumes independently of S42.
    area = p[154].split("Area F (a) ")[1].split("Area F (fishes)")[0].split()
    trench = p[154].split("Entrance 3 (SEx trench) ")[1].split(" (a)")[0].split()
    assert Q(area[5]) == sum(map(Q,area[1:5]))
    assert Q(area[10]) == sum(map(Q,area[6:9]))
    assert Q(trench[-1]) == sum(map(Q,trench[-5:-1]))
    volumes = [Q(area[5]), Q(area[10])+Q(trench[-6]), Q(trench[-1])]
    u8 = p[154].split("Area F (U8 lithics) ")[1].split("Entrance 3")[0].split()
    stone = [sum(tools[:3])/Q(u8[4]), (tools[3]+spits[0])/(Q(u8[9])+Q(trench[-6])),
             sum(spits[1:])/volumes[2]]
    print("stone N/m3 FB4 FB3 FB2",fmt(stone))
    print("FB4/FB3 shell per stone count after volume adjustment",
          fmt([pool("FB4")/pool("FB3")*stone[1]/stone[0]]))
    gast,biv = totals(p[160]),totals(p[161])
    print("phase m3 specimen count minimum count per m3 then S42 volume and densities")
    for j,name in enumerate(("FB4","FB3","FB2")):
        v = volumes[j]
        a,b = [gast[k]+biv[k] for k in (2*j,2*j+1)]
        tab = p[173].split(name+" MIS ")[1].split()
        print(name,float(v),a,b,fmt([a/v,b/v]),tab[4],tab[10],tab[12])
        assert abs(a/v-int(tab[10])) < 1 and round(b/v)==int(tab[12])
        if name == "FB3":
            print("using printed volume",fmt([a/Q(tab[4]),b/Q(tab[4])]))
    fish = int(p[164].rsplit(" TOTAL ",1)[1].split()[4])
    fishvol = Q(p[154].split("Area F (fishes) (b) ")[1].split()[5])
    print("FB4 fish",fish,fmt([fishvol,fish/fishvol,fish/volumes[0]]))
    assert round(fish/fishvol) == 458


if __name__ == "__main__":
    run(read(*sys.argv[1:]))
