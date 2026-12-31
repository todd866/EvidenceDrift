"""Sensitivity audit of USPSTF depression outcomes, Tables 8–9, Figure 4 and Appendix E."""
from math import exp, log, sqrt
from scipy.optimize import minimize_scalar
from scipy.stats import t

# Study, population, design per Table 8, unscreened control per p21,
# analysed n, OR, lower, upper. Use Table 9 precision for Whooley.
data = [
    ('Williams','general','RCT',True,218,.67,.37,1.21),
    ('Glavin','postpartum','CCT',False,1489,.50,.30,.80),
    ('Leung','postpartum','RCT',True,462,.53,.32,.86),
    ('Morrell','postpartum','RCT',False,2659,.67,.52,.86),
    ('Wickberg','pregnant','CCT',False,618,.80,.48,1.35),
    ('MacArthur','postpartum','RCT',True,1503,.47,.31,.76),
    ('Whooley','older','RCT',False,206,.70,.38,1.26),
    ('van der Zee','postpartum','CCT',True,3089,.30,.13,.66),
]

def pool(rows):
    def fit(tau2):
        w = [1/(v+tau2) for y,v in rows]
        mu = sum(y*r for (y,v),r in zip(rows,w))/sum(w)
        q = sum(r*(y-mu)**2 for (y,v),r in zip(rows,w))
        return log(sum(w))-sum(map(log,w))+q,mu,q,w
    tau2 = minimize_scalar(lambda u:fit(u)[0],bounds=(0,5),method='bounded',
                           options={'xatol':1e-12}).x
    if fit(0)[0]<=fit(tau2)[0]:
        tau2=0
    _,mu,q,w = fit(tau2)
    df = len(rows)-1
    delta = t.ppf(.975,df)*sqrt(q/df/sum(w))
    guarded = t.ppf(.975,df)*sqrt(max(1,q/df)/sum(w))
    return [round(v,5) for v in (exp(mu),exp(mu-delta),exp(mu+delta),exp(mu-guarded),exp(mu+guarded),tau2,max(w)/sum(w))]


def count(group):
    return sum(x[4] for x in group)

randomised = [x for x in data if x[2]=='RCT']
perinatal = [x for x in data if x[1] in ('postpartum','pregnant')]
direct = [x for x in randomised if x[3]]
assert (count(data),count(randomised),count(perinatal),count(direct)) == (10244,5048,9820,2183)
print('group k n OR lower upper guarded_lo guarded_hi tau² max_weight')
for label,group in [('all',data), ('postpartum',[x for x in data if x[1]=='postpartum']),
                    ('broader_Dutch',data[:-1]+[(*data[-1][:4],3089,.38,.24,.61)]), ('RCT',randomised), ('RCT_unscreened',direct),
                    ('perinatal',perinatal), ('other',[x for x in data if x not in perinatal])]:
    rows = [(log(o),(log(u/l)/3.92)**2) for *_,o,l,u in group]
    result = pool(rows)
    print(label,len(group),count(group),*result)
    if label=='all':
        assert [round(x,2) for x in result[:3]] == [.60,.50,.73]
    if label=='postpartum':
        assert [round(x,2) for x in result[:3]] == [.54,.40,.73]

# Figure 4, printed p.125. OR > 1 favours the programme.
# Each row contains name, analysed n, OR, lower and upper limits.
figure = [
    ('Williams',218,1.48,.82,2.67),
    ('Bergus',51,1.70,.56,5.20),
    ('Wells',1156,1.51,1.18,1.93),
    ('Rost',189,1.51,.79,2.90),
    ('Jarjoura',61,2.30,.69,7.70),
    ('Callahan',136,1.15,.41,3.22),
    ('Bijl',123,.89,.43,1.85),
    ('van der Weele',210,.66,.33,1.32),
    ('Whooley',206,1.43,.79,2.58),
    ('MacArthur',1503,2.13,1.36,3.33),
    ('Leung',462,1.90,1.16,3.11),
    ('Morrell',418,1.67,1.06,2.64),
    ('Glavin',144,2.34,1.10,4.97),
    ('van der Zee',3089,3.33,1.48,7.51),
    ('Yawn',397,1.74,1.05,2.87),
    ('Wickberg',85,4.81,1.81,12.80),
]
remission = [('Williams',97,2.51,.98,6.44)] + figure[1:]
general = figure[:5]

# Inferred by matching Figure 4 rows against Table 9 subgroup n and intervals.
subset = [figure[i] for i in (1,2,3,5,6,11,12,15)]
print('group n OR lower upper guarded_lo guarded_hi tau² max_weight')
for label, group, expected in [
        ('combined',figure,(8448,1.63,1.37,1.95)),
        ('general',general,(1675,1.53,1.38,1.70)),
        ('remission',subset,(2302,1.58,1.23,2.02)),
        ('general_remission',subset[:3],(1396,1.52,1.41,1.63)),
        ('general_plus_Williams',subset[:3]+remission[:1],None),
        ('all_plus_Williams',subset+remission[:1],None),
        ('combined_swap_Williams',remission,None),
        ('general_swap_Williams',remission[:5],None),
        ('general_remission_without_Wells',subset[:1]+subset[2:3],None)]:
    n_total = sum(x[1] for x in group)
    assert len({x[0] for x in group}) == len(group)
    result = pool([(log(o),(log(u/l)/3.92)**2) for _,n,o,l,u in group])
    print(label,n_total,*result)
    if expected:
        assert (n_total, *(round(x,2) for x in result[:3])) == expected


# Figure 4, p.125, same order as figure. Rates in tenths of one percent.
printed = [
    (97,153,634,35,65,538),(12,24,520,10,27,380),
    (463,770,601,193,386,501),(30,97,310,21,92,230),
    (11,33,320,5,28,170),(10,76,132,7,60,117),
    (35,58,603,41,65,631),(17,107,159,23,103,223),
    (56,97,577,55,109,505),(686,801,856,553,702,788),
    (201,231,870,180,231,779),(179,271,661,80,147,544),
    (75,96,781,29,48,604),(1832,1843,994,1215,1246,975),
    (98,219,450,60,178,350),(22,42,524,8,43,186),
]
assert len(figure)==len(printed)
flags = []
for (name,total,*_), (a,n,r,c,m,s) in zip(figure,printed):
    assert n+m==total
    for arm,k,size,rate in [('I',a,n,r),('C',c,m,s)]:
        tolerance = 10 if rate%10==0 else 1
        if 2*abs(1000*k-size*rate)>size*tolerance:
            possible = any(2*abs(1000*h-size*rate)<=size*tolerance for h in range(size+1))
            flags.append((name,arm,possible))
            print(name,arm,k,size,rate,'other count possible',possible)
assert flags == [('Bergus','I',False),('Bergus','C',False),('Wells','C',False),
                 ('Jarjoura','I',False),('Jarjoura','C',False),('Yawn','C',True)]


# Wells Table 5: symptom-positive percentages in tenths, SE in percentage
# points, absolute t statistic. Appendix E Table 4: complementary events.
wells = [
    ('CESD26',554,1.9,644,2.5,2.84,343,770,137,386,(1.46,1.13,1.88)),
    ('CESD52',545,1.9,614,2.6,2.10,342,752,144,374,(1.33,1.03,1.72)),
    ('CIDI26',399,1.8,499,2.5,3.22,463,770,193,386,(1.51,1.18,1.93)),
    ('CIDI52',416,1.9,512,2.7,2.82,439,752,183,374,(1.46,1.14,1.88)),
]


def interval(y,se):
    return tuple(round(exp(y+i*se),2) for i in (0,-1.96,1.96))


def check_wells():
    impossible = []
    for name,i,si,j,sj,tstat,a,n,c,m,reported in wells:
        for arm,rate,k,size in [('I',1000-i,a,n),('C',1000-j,c,m)]:
            assert (size*rate+500)//1000 == k
            if all(2*abs(1000*h-size*rate)>size for h in range(size+1)):
                impossible.append((name,arm))
        crude = log(a*(m-c)/(c*(n-a)))
        binomial = sqrt(1/a+1/(n-a)+1/c+1/(m-c))
        assert interval(crude,binomial) == reported
        # Sensitivity: t assumed to test the difference in standardized
        # predictions. Approximate their covariance before logit transformation.
        p,q = (1000-i)/1000,(1000-j)/1000
        si,sj = si/100,sj/100
        cov = (si**2+sj**2-((p-q)/tstat)**2)/2
        assert abs(cov) <= si*sj
        u,v = 1/(p*(1-p)),1/(q*(1-q))
        var = (u*si)**2+(v*sj)**2-2*u*v*cov
        y = log(p*(1-q)/(q*(1-p)))
        print(name, 'binomial',reported,'delta',interval(y,sqrt(var)))
        if name == 'CIDI26':
            for label,group in [('general',subset[:3]),('overall',subset)]:
                estimates = [(y,var) if key=='Wells' else (log(o),(log(hi/lo)/3.92)**2)
                             for key,_,o,lo,hi in group]
                print(label,'delta',pool(estimates))
    print('unattainable at supplied denominator',impossible)
    assert len(impossible)==5


check_wells()


# Yawn Table 4. Each tuple gives responders and whole percentages for
# mutually exclusive yes/no strata. Only use splits summing to 60 or 98.
splits = {
    'history': ((33,33,27,38),(40,41,58,48)),
    'married': ((33,37,27,33),(44,50,54,29)),
    'age': ((38,36,22,33),(49,42,49,48)),
    'stress': ((41,33,19,40),(58,39,40,61)),
    'education': ((32,37,28,33),(48,48,50,42)),
}


def compatible(k,pct):
    # For these rates n <= 200*k/(2*pct-1), allowing both ties.
    return {n for n in range(k,200*k//(2*pct-1)+1) if abs(100*k-n*pct)*2 <= n}


for i,(events,rate) in enumerate([(60,35),(98,45)]):
    common = compatible(events,rate)
    for label,arms in splits.items():
        a,b,c,d = arms[i]
        assert a+c == events
        sizes = {x+y for x in compatible(a,b) for y in compatible(c,d)}
        print(i,label,min(sizes),max(sizes))
        if label=='married' and i==1:
            assert min(sizes)==272
        common &= sizes
    print('compatible common n',sorted(common))
    assert common == [{171,172,173},set()][i]

for j in [1,4,14]:
    a,n,_,c,m,_ = printed[j]
    raw = interval(log(a*(m-c)/((n-a)*c)),sqrt(1/a+1/(n-a)+1/c+1/(m-c)))
    print(figure[j][0],raw)
    assert (raw==figure[j][2:]) == (j!=14)

for label,group in [('combined',figure),('general',general),('remission',subset),
                    ('general_remission',subset[:3]),('postpartum',figure[9:15])]:
    retained = [r for r in group if r[0] not in {'Bergus','Jarjoura','Yawn'}]
    print(label,'retained',len(retained),sum(r[1] for r in retained),
          pool([(log(o),(log(hi/lo)/3.92)**2) for _,_,o,lo,hi in retained]))

# Keep the other study estimates fixed. Do not replace adjusted effects
# with odds ratios derived from uncertain raw denominators.
for label, group in [('combined',figure),('postpartum',figure[9:15])]:
    retained = [r for r in group if r[0] != 'Yawn']
    assert len(retained) == len(group)-1
    for variant, rows in [('with',group),('without',retained)]:
        print(label,variant,'Yawn',sum(r[1] for r in rows),
              pool([(log(o),(log(hi/lo)/3.92)**2) for _,_,o,lo,hi in rows]))
assert all(r[0] != 'Yawn' for r in subset + data)
