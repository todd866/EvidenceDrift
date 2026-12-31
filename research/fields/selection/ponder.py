"""Morrell PoNDER, 6 months. Audit PSI labels, dispersion and contrast selection."""
from math import sqrt
from subprocess import check_output
from sys import argv

# n, mean, sample SD. Total, then parenting distress, interaction, difficult child.
# Trial Tables 23 and 40. Order within each row: control, intervention.
groups = {
    'at risk': [
        ((106,139.6,20.4),(211,148.9,17.0)),
        ((114,38.1,9.5),(229,41.3,8.8)),
        ((118,53.6,6.9),(231,55.7,5.8)),
        ((113,48.1,7.7),(217,51.5,6.9))],
    'all': [
        ((698,155.9,16.9),(1310,157.9,15.3)),
        ((766,46.3,9.0),(1422,47.4,8.6)),
        ((776,56.9,4.8),(1435,57.1,4.5)),
        ((740,52.8,6.0),(1365,53.3,5.6))]
}


def lines(path):
    return [' '.join(line.split()) for line in
            check_output(['pdftotext','-layout',path,'-'],text=True).splitlines()]


def verify(trial,*reports):
    source = lines(trial)
    for rows in groups.values():
        for pair in rows:
            s = ' '.join(str(num) for arm in pair for num in arm)
            assert any(s in line for line in source), s
    assert any('higher score in PSI' in line for line in source)
    for path in reports:
        report = lines(path)
        pd = [line for line in report if 'PSI-PD Worse' in line]
        assert len(pd)==2 and '47.4' in pd[0] and '41.3' in pd[1]
        j, = [i for i,line in enumerate(report) if 'FU=139.6' in line and 'FU=148.9' in line]
        assert '(50.4)' in report[j+1] and '9.2' in report[j]
        print(path, 'direction labels and SD confirmed')


def bound(rows,arm):
    n,_,s = rows[0][arm]
    parts = [pair[arm] for pair in rows[1:]]
    assert min(k for k,_,_ in parts)>=n
    # Restrict each component to complete cases and re-centre.
    # Neither operation can increase its sum of squared deviations.
    ss = [(k-1)*(sd+.05)**2 for k,_,sd in parts]
    return sum(map(sqrt,ss))/sqrt(n-1),sqrt(3*sum(ss)/(n-1))


if __name__=='__main__':
    if len(argv)>1:
        verify(*argv[1:])
    for label,rows in groups.items():
        for arm in (0,1):
            tight,loose = bound(rows,arm)
            assert rows[0][arm][2] <= tight <= loose
            print(label,arm,'triangle and Cauchy bounds',tight,loose)
    assert bound(groups['at risk'],0)[1] < 50.35
    for sd in [20.4,50.4]:
        pooled = sqrt((105*sd**2+210*17**2)/315)
        print(sd,'descriptive d',(148.9-139.6)/pooled)
