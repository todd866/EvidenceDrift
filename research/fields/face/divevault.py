"""Cross-trait lookups using published summary statistics only."""
import gzip
from concurrent.futures import ThreadPoolExecutor
from hashlib import file_digest
from pathlib import Path
import re
import sys
from pyliftover import LiftOver
from vaultlookup import BASE,get,linear,lines

# GRCh38 coordinate and counted/other allele, matching the prior notes.
LOCI = {
    'rs66930627':('1',161704797,'CT'),
    'rs10917724':('1',161704696,'AT'),
    'rs67618914':('1',161704842,'GC'),
    'rs3008052':('6',165653494,'TC'),
    'rs2983527':('6',165652745,'AG'),
    'rs3008050':('6',165650553,'TC'),
    'rs3008049':('6',165650129,'GA'),
}


def shape(root,num):
    study = "GCST"+str(90270326+num)
    url = f"{BASE}/{study}/harmonised/{study}.h.tsv.gz"
    meta = get(root,url+"-meta.yaml").decode()
    segment = int(re.search(r"\(segment (\d+)\)",meta)[1])
    assert "GRCh38" in meta and "1-based" in meta
    assert sorted(map(int,re.findall("sample_size: (\\d+)",meta)))==[2574,4198]
    table = linear(get(root,url+".tbi"))
    header = next(lines(get(root,url,0))).decode().strip().split("\t")
    assert header[7:10]==["p_value","rsid","rs_id"]
    result = {}
    for rs,(c,pos,pair) in LOCI.items():
        addr = table[c][(pos-1)//16384]
        for row in lines(get(root,url,addr>>16),addr%65536):
            v = row.decode().strip().split("\t")
            assert v[0]==c
            x = int(v[1])
            if x>pos:
                break
            if x==pos and rs in v[8:10] and set(v[2:4])==set(pair):
                assert rs not in result
                result[rs] = float(v[7])
        else:
            raise ValueError((study,rs,'range incomplete'))
    return segment,result


def vault(root):
    with ThreadPoolExecutor(max_workers=3) as pool:
        a = dict(pool.map(lambda i:shape(root,i),range(1,16)))
    assert set(a)==set(range(1,16))
    return a

PAN = 'https://pan-ukb-us-east-1.s3.amazonaws.com/sumstats_flat_files/continuous-3148-both_sexes-irnt.tsv.bgz'
GROUPS = ('meta_hq','AFR','AMR','CSA','EAS','EUR','MID')


def heel(root):
    with (root/'reverse.gz').open('rb') as f:
        assert file_digest(f,'sha256').hexdigest()=='14a712e8e147d9fc8e9d87d51977b46f6f8ddb93efbe5d0843d86b6205f587b1'
    lift = LiftOver(str(root/'reverse.gz'))
    idx = linear(get(root,PAN+'.tbi'))
    header = next(lines(get(root,PAN,0))).decode().strip().split('\t')
    assert header[:4]==['chr','pos','ref','alt']
    for rs,(c,pos,pair) in LOCI.items():
        (chrom,y,strand,_), = lift.convert_coordinate('chr'+c,pos-1)
        assert chrom=='chr'+c and strand=='+'
        addr = idx[c][y//16384]
        for row in lines(get(root,PAN,addr>>16),addr%65536):
            v = dict(zip(header,row.decode().split('\t'),strict=True))
            if (v['chr'],int(v['pos']),v['alt']+v['ref'])==(c,y+1,pair):
                yield rs,y+1,v
                break
        else:
            raise ValueError((rs,y+1))


def older(root,positions):
    path = root/'heel.gz'
    with path.open('rb') as f:
        assert file_digest(f,'sha256').hexdigest()=='bb5fa6e079a06f9129ae37f94f11f1feb90bb04f995f3c4544a4e6ac3f8fc4ac'
    want = {rs.encode():rs for rs in LOCI}
    result = {}
    with gzip.open(path,'rb') as f:
        assert next(f).split()[12]==b'P.NI'
        for line in f:
            rid = line.split(b'\t',2)[1]
            if rid in want:
                rs = want[rid]
                c,_,pair = LOCI[rs]
                v = line.decode().split()
                assert v[2]==c and int(v[3])==positions[rs] and set(v[4:6])==set(pair)
                assert rs not in result
                result[rs] = v[12]
    print('Morris P.NI')
    for rs in LOCI:
        print(rs,result.get(rs,'absent'))


def main(root):
    a = vault(root)
    print('P by vault segment 1-15, minimum segment')
    for rs in LOCI:
        p = [a[j][rs] for j in range(1,16)]
        print(rs,*(f'{v:.7g}' for v in p),p.index(min(p))+1)
    print('heel marker, GRCh37 position, allele, sample, frequency, beta, SE, 95% limits, p, low confidence')
    positions = {}
    for rs,pos,v in heel(root):
        positions[rs] = pos
        for g in GROUPS:
            b,e,p = [float(v[tag+'_'+g]) for tag in ('beta','se','neglog10_pval')]
            print(rs,pos,v['alt'],g,v['af_'+g],b,e,f'{b-1.96*e:.6f}',f'{b+1.96*e:.6f}',
                  f'{10**-p:.6g}',v.get('low_confidence_'+g,'-'))
    older(root,positions)


if __name__=='__main__':
    main(Path(sys.argv[1]))
