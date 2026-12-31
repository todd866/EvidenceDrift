"""Section geometry from Table 1, DOI 10.1537/ase1911.92.69.
Selected area and polar moment entries. No scans used.
"""
from fractions import Fraction as Q
import hashlib
from math import sqrt
import subprocess
from browear import source, EAST

URL = "https://www.jstage.jst.go.jp/article/ase1911/92/2/92_2_69/_pdf"
SHA = "cf31fb714036b2e4e3a80883a5f4bd47f67cd4f757b5cf8cad63e2a54588fcb0"
# Columns in each block are the numbered archaeological specimens I through IV
# and printed male and female means. Area in tenths of mm^2 and J in mm^4.
DATA = {
    "femur": [(3560,38050),(2710,20630),(3400,26320),(2300,18930),(3565,39530),(2740,26760)],
    "tibia": [(2760,24660),None,(2930,18310),(1930,12750),(2933,30860),(1788,15570)],
    "fibula": [(726,1384),None,(777,1503),(380,678),(768.4,2147),(522.3,1336)],
}


# Recent reference n, SD of area in tenths of mm^2 and SD of J in mm^4.
REFERENCE = {
    "femur": {4:(20,526,9770),5:(11,544,8210)},
    "tibia": {4:(22,441,7160),5:(20,447,4670)},
    "fibula": {4:(22,118.2,702),5:(20,100.2,424)},
}


def weighted_factor(n,avg,sd):
    # mean(A^2) / mean(A)^2 given the sample SD
    return 1+Q(n-1,n)*(Q(str(sd))/Q(str(avg)))**2


def ratio(point, ref):
    a,j = point
    b,k = ref
    area = Q(str(a))/Q(str(b))
    moment = Q(j,k)
    return area,moment,moment/area**2


def check():
    raw = subprocess.check_output(["curl","-fsSL","--retry","2","--max-time","60",URL])
    assert hashlib.sha256(raw).hexdigest()==SHA
    text = source(EAST)
    assert "Minatogawa 1 rt posteroinferior moderate cylinder along meatus 1" in text
    assert "Minatogawa 2 rt medium growths mid-posterior and posteroinferior 2" in text
    assert "Minatogawa 4 rt three small knobs posterosuperior, posteroinferior and anteroinferior 1" in text
    assert "Minatogawa 3 " not in text


def run():
    print("relative to printed means: area J J/area^2 radius-of-gyration linear-scale-at-equal-J")
    for label,i,ref in [("I",0,4),("II",1,5),("III",2,5),("IV",3,5),("IV-alt",3,4)]:
        for bone,values in DATA.items():
            if values[i] is None:
                continue
            a,j,q = ratio(values[i],values[ref])
            assert a*a*q == j
            print(label,bone,*(f"{float(x):.4f}" for x in (a,j,q,sqrt(j/a),float(j)**0.25)))
    print("relative to A^2 weighted shape, then area and J in SD from reference")
    for label,i,ref in [("I",0,4),("IV",3,5),("IV-alt",3,4)]:
        for bone,v in DATA.items():
            n,sd,sj = REFERENCE[bone][ref]
            a,j,q = ratio(v[i],v[ref])
            corrected = q*weighted_factor(n,v[ref][0],sd)
            z = [(v[i][k]-v[ref][k])/s for k,s in enumerate((sd,sj))]
            print(label,bone,*(f"{float(x):.4f}" for x in (corrected,*z)))
    for ref in (5,4):
        pairs = [ratio(v[i],v[r]) for v in DATA.values() for i,r in [(0,4),(3,ref)]]
        for col in range(3):
            values = [x[col] for x in pairs]
            print("IV reference",ref,"column",col,"below mean ratio",sum(v<1 for v in values),
                  "below 0.9",sum(v<Q(9,10) for v in values))
    # Compare individuals with an observed ear grade and available femur.
    print("II relative to IV femur A J J/A^2",*(round(float(x),4) for x in ratio(*[DATA["femur"][i] for i in (1,3)])))


if __name__=="__main__":
    check()
    run()
