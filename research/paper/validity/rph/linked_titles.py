"""Check whether the primary measure name omits birth information."""
from pathlib import Path
import csv,sys,re
from linked import read
import intent_fetch


if __name__=='__main__':
    path=Path(sys.argv[1])
    if not path.exists():
        intent_fetch.PARAMS['fields']='NCTId,BriefTitle,OutcomesModule,ConditionsModule'
        intent_fetch.fetch(path)
    d=read(path,'454a8420ad962730b8dfda8be93861747ebf6ae789e214346f52df4d5dd5245f')
    with open('first.csv') as f:
        for r in csv.DictReader(f):
            if r['reproductive']=='1' and r['primary']=='0':
                om=d[r['study']]['protocolSection'].get('outcomesModule',{})
                if any(re.search(r'\blive[ -]?(birth|born)',' '.join(o.values()),re.I)
                       for o in om.get('primaryOutcomes',[])):
                    print(r['study'])
