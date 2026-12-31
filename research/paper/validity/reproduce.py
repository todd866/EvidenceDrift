"""Offline cross-check of committed outputs against frozen study directories.

Pass the snapshot root containing validity26 and blind26/ist. Code and expected
outputs come from this checkout, never the snapshot. Only digests are printed
on mismatch. No model calls, acquisition or publication.
"""
import hashlib,os,subprocess,sys,tempfile
from pathlib import Path
from importlib.metadata import version

HERE=Path(__file__).resolve().parent
BLIND=HERE.parent/'followed/blind'
ROOT=Path(sys.argv[1]).resolve()
V=ROOT/'validity26'
I=ROOT/'blind26/ist'
env=dict(os.environ,OPENBLAS_NUM_THREADS='1',OMP_NUM_THREADS='1',PYTHONDONTWRITEBYTECODE='1',PYTHONNOUSERSITE='1')
env['SHEETTRACE_SNAPSHOT']=str(ROOT)
env.pop('PYTHONPATH',None)
env.pop('PYTHONOPTIMIZE',None)
fail=[]
def digest(b):return hashlib.sha256(b).hexdigest()

def lean(file):
    return ['lean','+leanprover/lean4:v4.36.0',str(HERE/file)]

def run(cmd,path,expected=None):
    p=subprocess.run(cmd,cwd=path,capture_output=True,env=env)
    label=expected.name if expected else Path(cmd[-1]).name
    if label=='test_*.py':
        label=path.name+'-tests'
        import re
        count=re.search(rb'Ran (\d+) tests?',p.stderr)
        if not count or int(count[1])==0:fail.append(label)
        else:print('tests run',path.name,int(count[1]))
    if label in ('backup.txt','escalation.txt'):
        file={'backup.txt':'Margin.lean','escalation.txt':'Escalation.lean'}[label]
        p.stdout+=subprocess.run(lean(file),cwd=HERE,capture_output=True,env=env,check=True).stdout
    if p.returncode or (expected and p.stdout!=expected.read_bytes()):
        fail.append(label)
        print('FAIL',label,p.returncode,digest(p.stdout),digest(p.stderr))
    else:
        print('OK',label,digest(p.stdout) if expected else 'exit 0')

print('python',sys.version.split()[0],*[x+'='+version(x) for x in ['scipy','numpy','pyreadr','pandas','openpyxl']])
for manifest in ('frame','posted','domains'):
    count=0
    for line in (HERE/(manifest+'.sha256')).read_text().splitlines():
        h,f=line.split()
        if digest((V/f).read_bytes())!=h:fail.append(f)
        count+=1
    print('source pages checked',manifest,count)
def check(src,work,script,output,*args):
    run([sys.executable,str(src/(script+'.py')),*args],work,src/output)
for name in ['antler','attendance','backup','contrasts','coverage_shift','domain_sensitivity','domains','dose_check','duality','escalation','fisher','posted','remission','turner']:
    check(HERE,V,name,('antler_summary' if name=='antler' else name)+'.txt')
for name,out in [('endpoint_summary','endpoint.txt'),('endpoint_ledger','endpoint_ledger.tsv'),
                 ('selection','mix.txt'),('selection_check','composition_check.txt')]:
    check(HERE,V,name,out)
check(HERE,V,'selection','composition.txt','census')
for name in ('ist','response','information','robustness'):
    check(HERE,I,name,name+'.txt')
for name,out in [('benchmark','benchmark'),('score','summary'),('receipt_score','receipt'),
                 ('calibration','calibration'),('resolution','resolution'),('action_audit','action_audit')]:
    check(BLIND,I,name,out+'.txt')
psy=ROOT/'psy26'
for name,arg in [('psych',psy),('stroke_mood',psy/'11298115.aws.xml'),('psychedelic',psy/'psi.xml')]:
    check(HERE,psy,name,name+'.txt',str(arg))
with tempfile.TemporaryDirectory() as tmp:
    check(HERE,Path(tmp),'warning_score','warnings.txt',str(ROOT/'warnings26/ratings'))
    ledger=Path(tmp,'warnings.tsv').read_bytes()
    if ledger!=(HERE/'warnings.tsv').read_bytes():fail.append('warnings.tsv')
    else:print('OK warnings.tsv',digest(ledger))
if not (I/'replay/masked.json').is_file():raise SystemExit('Missing replay input')
check(BLIND,I,'batch_replay','replay.txt')
check(BLIND,I,'verify_replay','verify_replay.txt')
check(BLIND,ROOT/'depart26','source_score','versions.txt')
check(HERE,psy,'return_probe','returns.txt')
check(HERE,psy,'coupling','coupling.txt')
for script,out in [('policy_score','policy'),('interval_check','interval'),('policy_verify','policy_verify'),('policy_spread','policy_spread')]:
    check(BLIND,I,script,out+'.txt')
for src in (HERE,BLIND):
    run([sys.executable,'-m','unittest','discover','-s',str(src),'-p','test_*.py'],src)
for src in sorted(HERE.glob('*.lean')):
    logs={'Antler':'antler_proof.txt','Remission':'remission_proof.txt','Response':'proof.txt','Psych':'psych_proof.txt','StrokeMood':'stroke_mood_proof.txt',
          'CodeReturn':'code_return_proof.txt','SystemEthics':'system_ethics_proof.txt'}
    run(lean(src.name),HERE,HERE/logs[src.stem] if src.stem in logs else None)
if fail:raise SystemExit('Failed: '+', '.join(fail))
print('All listed checks passed')
