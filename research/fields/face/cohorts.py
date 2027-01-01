"""Recalculate the age and workforce summaries from ERAHS slides 4 and 5."""
import re
import sys
import pymupdf

def numbers(page):
    return [int(n) for n in re.findall(r'\b\d+\b',re.sub(r'\([\d.]+\)','',page.get_text().replace(',','')))]

def report(doc):
    age=numbers(doc[3])
    jobs=numbers(doc[4])
    print("year divers under50 fishers diver% under50/divers%")
    for year in (1970,1980,1990,2000,2010,2016):
        i=age.index(year)+1
        j=jobs.index(year)+1
        total,fishers,percent=jobs[j:j+3]
        assert total==age[i] and round(100*total/fishers)==percent
        bins=age[i+1:i+1+{2010:2,2016:6}.get(year,3)]
        assert sum(bins)==total
        young=sum(bins[:1 if year==2010 else 2])
        print(year,total,young,fishers,'%.2f %.2f'%(100*total/fishers,100*young/total))
        if year==1980:
            pool=bins[0]
        if year==2000:
            later=young
            pool2=bins[0]
        if year==2016:
            later2=bins[0]
    for earlier,after in [(pool,later),(pool2,later2)]:
        print("earlier pool, later band, minimum additions, minimum percent",
              earlier,after,after-earlier,'%.2f'%(100*(after-earlier)/after))
    # Nearest-tenth percentages. Vary only the older count and the two later counts.
    def bounds(total,tenths):
        allowed=[n for n in range(total+1) if abs(2000*n-2*tenths*total)<=total]
        return min(allowed),max(allowed)
    print("1980 upper, 2000 lower (two bands), conservative gap")
    hi=bounds(7804,98)[1]
    lo=sum(bounds(5789,t)[0] for t in (1,221))
    print(hi,lo,lo-hi)

if __name__=="__main__":
    with pymupdf.open(sys.argv[1]) as doc:
        report(doc)
