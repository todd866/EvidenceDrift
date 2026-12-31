"""Keep the classification and exact input/output digests without copying abstracts."""
from endpoints import PROMPT
from endpoint_summary import evidence,lexical
from posted_fetch import read,key,Path,hashlib,json
def digest(b):return hashlib.sha256(b).hexdigest()
def ledger():
    assert Path('endpoint.txt').is_file()
    papers=read('papers.json')
    links=read('literal.json')
    assert len(links)==268 and sum(map(len,links.values()))==382
    trials={key(x):x['protocolSection'] for p in Path('linked').glob('*.json') for x in read(p)['studies']}
    print('trial','pmid','category','literal','short_digit_literal','lexical_choice','prompt_sha256','response_sha256',sep='\t')
    for k,ids in sorted(links.items()):
        record=trials[k]
        first=record['outcomesModule']['primaryOutcomes'][:1]
        choice=lexical(first[0]['measure'],ids,papers)
        for p in sorted(ids,key=int):
            prompt=PROMPT+json.dumps([record['identificationModule'],first,papers[p]],ensure_ascii=False)
            b=Path('endpoint',k+'-'+p).read_bytes()
            c,l,r=evidence(json.loads(b),papers[p]['abstract'])
            print(k,p,c,int(l),int(r),int(p==choice),digest(prompt.encode()),digest(b),sep='\t')
if __name__=='__main__':ledger()
