"""Paired synthetic controls calibrated to header sizes. No clinical material in prompts."""
import fcntl
import hashlib
import json
from pathlib import Path
from random import Random
import subprocess
import sys
from cap_screen import run

PROMPT="""Audit these independent synthetic tables. Do not use tools, files, browsing or external data. Each row is a separate binary characteristic, always over its table's full N. Rows may overlap. Each pair is [count, percent] rounded to the nearest tenth, exact ties rounded up. Identify every row with a wrong percentage. Any number of rows may be wrong, including none. Return ONLY a JSON array of objects, one per table: {"id":"copy ID","wrong":[1,3]}. Use one-based row numbers and [] if none. No prose.\n"""
MODEL='gemini-4-neon-high'


def tick(c,n):
    return (2000*c+n)//(2*n)


def plan(folder):
    counts={}
    for key,r in run(folder):
        if r[8]=='fixed' and 0<r[5]<r[7]:
            counts.setdefault(key,[]).append(r[7])
    rng=Random(295817)
    profiles=[]
    for key in sorted(counts):
        if len(counts[key])>=9:
            n=rng.choice(counts[key])
            raw=[rng.randint(1,n-1) for _ in range(36)]
            profiles.append((key,n,raw,rng.randrange(6),rng.choice([3,11,27,51])))
    if len(profiles)!=32:
        raise ValueError('expected 32 profiles')
    rng.shuffle(profiles)
    batches=[[] for _ in range(16)]
    for i,(key,n,raw,target,delta) in enumerate(profiles):
        for phase in range(4):
            condition=(phase+i)%4
            length=36 if condition//2 else 6
            bad=bool(condition%2)
            items=[[x,tick(x,n)/10] for x in raw[:length]]
            if bad:
                t=tick(raw[target],n)
                items[target][1]=(t+delta if t<=500 else t-delta)/10
            table=dict(id=f'Q{rng.getrandbits(48):012x}',N=n,rows=items)
            batches[phase*4+i//8].append(dict(profile=key,table=table,truth=[target+1] if bad else []))
    for batch in batches:
        rng.shuffle(batch)
    return batches


def prompt(batch):
    return PROMPT+json.dumps([p['table'] for p in batch],separators=(',',':'))


def validate(batch,answer):
    lengths={p['table']['id']:len(p['table']['rows']) for p in batch}
    if not isinstance(answer,list) or sorted(r['id'] for r in answer)!=sorted(lengths):
        raise ValueError('identity mismatch')
    for r in answer:
        indices=r['wrong']
        if not isinstance(indices,list) or any(type(i)!=int or i<1 or i>lengths[r['id']] for i in indices):
            raise ValueError('invalid row index')
        if len(set(indices))!=len(indices):
            raise ValueError('duplicate index')
    return {r['id']:sorted(r['wrong']) for r in answer}


def digest(batch):
    return hashlib.sha256((MODEL+prompt(batch)).encode()).hexdigest()


def drive(folder):
    root=folder/'length-controls'
    root.mkdir(exist_ok=True)
    with (root/'lock').open('a') as lock:
        fcntl.flock(lock,fcntl.LOCK_EX|fcntl.LOCK_NB)
        for i,batch in enumerate(plan(folder)):
            path=root/f'{i:02}.json'
            if path.exists():
                read(path,batch)
                continue
            print('start',i,flush=True)
            raw=root/f'{i:02}.raw'
            if not raw.exists():
                result=subprocess.run([str(Path.home()/'.local/bin/agy'),'-p',prompt(batch),
                    '--mode','plan','--disable-slash-commands','--model',MODEL],
                    capture_output=True,text=True,timeout=480)
                (root/f'{i:02}.log').write_text(result.stderr)
                result.check_returncode()
                raw.write_text(result.stdout)
            ans=json.loads(raw.read_text().strip().removeprefix('```json').removeprefix('```').removesuffix('```').strip())
            validate(batch,ans)
            tmp=path.with_suffix('.tmp')
            tmp.write_text(json.dumps(dict(digest=digest(batch),answer=ans)))
            tmp.replace(path)
            print('accepted',i,flush=True)


def read(path,batch):
    obj=json.loads(path.read_text())
    if obj['digest']!=digest(batch):
        raise ValueError('prompt changed')
    return validate(batch,obj['answer'])


if __name__=='__main__':
    drive(Path(sys.argv[1]))
