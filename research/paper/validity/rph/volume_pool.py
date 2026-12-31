"""Figure 3 (PMID 30086069). Study IDs are journal reference numbers or row labels."""
from math import exp, sqrt, erfc
from locking import odds
from scipy.stats import t

# Figure 3A. Deaths and totals in the two printed groups.
RAW = {
    '15': (10837,74316,6398,41014),
    '16': (494,3215,704,5135),
    '17': (687,3624,432,1790),
    '18I': (1173,4625,80,323),
    '18II': (215,725,193,668),
    'blunt': (561,3055,553,3219),
    'penetrating': (220,580,228,517),
    'lucas': (915,13813,713,11207),
    'margulies': (358,1112,166,642),
    '24': (1800,24876,1913,27962),
}
# Figure 3B. Log odds ratios and SEs as printed. Two strata for study 18.
ADJ = {'15':(-.1278,.0237), '17':(-.2744,.1379), '18I':(-.0101,.1417),
       '18II':(-.0513,.1275), '24':(-.3439,.0952)}


def pool(keys, modified=False):
    keys=list(keys)
    data=[ADJ[k] for k in keys]
    if len(data)<2 or len(set(keys))!=len(data):
        raise ValueError('need at least two distinct rows')
    weights=[s**-2 for _,s in data]
    center=sum(w*x for w,(x,_) in zip(weights,data))/sum(weights)
    q=sum(w*(x-center)**2 for w,(x,_) in zip(weights,data))
    tau2=max(0,(q-len(data)+1)/(sum(weights)-sum(w*w for w in weights)/sum(weights)))
    precision=sum(1/(s*s+tau2) for _,s in data)
    mean=sum(x/(s*s+tau2) for x,s in data)/precision
    if modified:
        df=len(data)-1
        scale=max(1,sum((x-mean)**2/(s*s+tau2) for x,s in data)/df)
        se=sqrt(scale/precision)
        radius=t.ppf(.975,df)*se
        return (exp(mean),exp(mean-radius),exp(mean+radius),q,tau2,2*t.sf(abs(mean)/se,df))
    return (exp(mean),exp(mean-1.96/sqrt(precision)),exp(mean+1.96/sqrt(precision)),
            q,tau2,erfc(abs(mean)*sqrt(precision/2)))


def drop(*studies):
    return [k for k in ADJ if k.rstrip('I') not in studies]


if __name__=='__main__':
    print('volume totals',list(map(sum,zip(*RAW.values()))))
    for label,keys in [('all', RAW),('matched labels', ADJ),('volume labels',drop('17'))]:
        print('volume crude',label,odds([RAW[k] for k in keys]))
    for omit in [(),('17',)]:
        print('volume modified HK',omit,pool(drop(*omit),True))
    for omit in [(),('17',),('15',),('24',),('18',),('17','15'),('17','24'),('17','18')]:
        print('volume adjusted omit',omit,pool(drop(*omit)))
