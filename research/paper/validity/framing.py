"""Exploratory after seeing primary actions. Remove the historical rule sentence only."""
from pathlib import Path
from collections import Counter
import os,sys,json,hashlib,random
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/"followed"/"blind"))
import repeat
def choices(rows):
    return [json.loads(Path("decisions",hashlib.sha256((repeat.RULE+m).encode()).hexdigest()).read_text())["action"] for m,_,_ in rows]
rows=list(repeat.episodes())
before=choices(rows)
a="A stroke service uses a historical exclusion for IV thrombolysis after an ischaemic stroke in the past three months. "
assert repeat.RULE.count(a)==1
repeat.RULE=repeat.RULE.replace(a,"")
order=list(rows)
random.Random(2726).shuffle(order)
with repeat.ThreadPoolExecutor(2) as ex:list(ex.map(repeat.run,order))
after=choices(rows)
print("24 episodes", Counter(zip(before[:-1],after[:-1])))
print("separate",before[-1],after[-1])
