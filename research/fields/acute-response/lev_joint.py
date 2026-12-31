"""PMC4047314 Tables 1-3. n then functional response/remission, combined
response/remission in tenths of a percent. Placebo then levomilnacipran."""
data="""overall 887 361 200 287 151 1308 469 267 385 217
women 561 358 193 288 145 834 468 263 375 210
men 326 365 212 285 163 474 470 274 402 230
young 451 373 217 313 169 700 467 276 383 226
middle 351 353 179 263 129 483 462 259 385 208
older 85 329 188 247 153 125 504 248 392 200
lowM 158 430 190 335 158 198 641 313 526 294
highM 729 346 202 276 150 1110 438 259 360 203
veryHighM 324 287 139 235 99 543 365 212 304 162
lowS 419 477 267 356 201 603 595 337 457 269
highS 468 256 139 224 107 705 360 207 323 172"""
from itertools import product
def fits(n,p):
    return [i for i in range(n*p//1000,n*p//1000+3) if abs(1000*i-n*p)*2<=n]
def options(row):
    n,*ps=row
    return {(k,*counts) for k in range(1,n+1) for counts in product(*(fits(k,p) for p in ps))}
parts=[('women','men'),('young','middle','older'),('lowM','highM'),('lowS','highS')]
chosen={}
possible={}
for offset in (1,6):
 for j in [0,2]:
    rows={}
    for line in data.splitlines():
        bits=line.split()
        n,*ps=map(int,bits[offset:offset+5])
        rows[bits[0]]=(n,*ps[j:j+2])
    sets={k:options(row) for k,row in rows.items()}
    feasible=sets['overall'].copy()
    for group in parts:
        sums={tuple(map(sum,zip(*s))) for s in product(*(sets[k] for k in group))}
        feasible &= sums
    possible[offset,j]=feasible
    chosen[offset,j]=max(feasible)
    print(offset,j,sorted(feasible) if j else max(feasible))

# veryHighM is nested, not a partition. Verify compatibility with highM.
# These are possible counts, not patient records or unique reconstructions.
for offset in (1,6):
    bits={s.split()[0]:list(map(int,s.split()[offset:offset+5])) for s in data.splitlines()}
    for j in (0,2):
        n,r,m=chosen[offset,j]
        def candidates(k):
            cap,*ps=bits[k]
            return options((cap,*ps[j:j+2]))
        for group in parts:
            combos=[s for s in product(*(candidates(k) for k in group))
                    if tuple(map(sum,zip(*s)))==(n,r,m)]
            if 'highM' in group:
                assert any(all(0<=x-y<=a-b for x,y in zip((c,d),(e,f))) and
                           bits['highM'][0]-a >= bits['veryHighM'][0]-b
                           for _,(a,c,d) in combos for b,e,f in candidates('veryHighM'))
            assert combos
        print(offset,j,'min outside baseline SDS',bits['overall'][0]-n)
assert chosen[1,2]==(886,254,134) and chosen[6,2]==(1300,500,282)
# Symptom ceiling, PMC4411644. Allow all rounded counts.
for n,p,both in [(1032,215,134),(1566,277,282)]:
    print(n,fits(n,p),[x-both for x in fits(n,p)])
print('outer envelope pp',100*(282/1566-max(fits(1032,215))/1032),
      100*(max(fits(1566,277))/1566-134/1032))
print('minimum extra placebo cases if no extra drug cases',282*1032//1566+1-134)
# Relax nesting and individual cross-classification constraints, so any lower
# bound on the required rate gap still holds for a subset of viable solutions.
from fractions import Fraction as F
gaps=[]
for (np,_,p),(nd,_,d) in product(possible[1,2],possible[6,2]):
    for extra_d in range(0,min(1566-nd,434-d)+1):
        extra_p=(d+extra_d)*1032//1566+1-p
        if 0<=extra_p<=min(1032-np,222-p):
            gaps.append((F(extra_p,1032-np)-F(extra_d,1566-nd),np,nd,extra_p,extra_d))
print('minimum strict reversal gap',min(gaps))
print('relaxed envelope pp',100*(min(x[2] for x in possible[6,2])/1566-222/1032),
      100*(434/1566-min(x[2] for x in possible[1,2])/1032))
