"""Byte pins and lexical theorem signatures only. No Lean dependencies needed."""
from hashlib import sha256
from urllib.request import urlopen
import json
import re

pin='a2bbc6fd79ca59f967fa6599169d1e688ca75185'
def get(path,digest=None):
    data=urlopen(f'https://raw.githubusercontent.com/openai/math/{pin}/lean/{path}',timeout=45).read()
    if digest:
        assert sha256(data).hexdigest()==digest,path
    return data.decode()

scope=get('docs/388.md','7d4bdb2720643ef7d14e0f2a1017900db9159f0d8ec2b9eea0e1550d2e3096f5')
assert len(re.findall(r'paper\.pdf',scope))==5
for name,target,solution in [
    ('NavierStokesStableBlowup','ae51f9f256c614e2f9a09eee5f902a92d5f9a691d018791f5d5e18c173c92184',
     '062973e76b5c91de4af27595ef28331579d3bed4c5f8b84640688c4f4eb92423'),
    ('NavierStokes','d9295e9122875c0801fbd660a060dc2190e8baf180fbf7363201cff03fe8e125',
     'e5768a3b542cd09ffc58887cbbd06e8de6ed8578c29d3695e55f081373527595')]:
    path='ComparatorChallenges/'+name
    cfg=json.loads(get(path+'.json'))
    challenge=get(path+'.lean',target)
    actual=get(cfg['solution_module'].replace('.','/')+'.lean',solution)
    for theorem in cfg['theorem_names']:
        start='theorem '+theorem.split('.')[-1]+' '
        def sig(src):
            assert src.count(start)==1
            return ' '.join(src.split(start)[1].split(':= by')[0].split())
        print(theorem,sig(challenge)==sig(actual))
        assert sig(challenge)==sig(actual)
