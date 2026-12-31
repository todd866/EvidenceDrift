"""Read only completed, identity-checked outputs. Never infer success from a filename."""
from collections import Counter
import json
from pathlib import Path
import sys
from null_pairs import assign


def verify(groups, files):
    seen = set()
    accepted = []
    pending = []
    for name, ids in groups.items():
        if len(ids)!=len(set(ids)) or seen.intersection(ids):
            raise ValueError(f"overlap in frame {name}")
        seen.update(ids)
        if name not in files:
            pending.extend(ids)
            continue
        rows = files[name]
        if sorted(r['id'] for r in rows)!=sorted(ids):
            raise ValueError(f"response not aligned to {name}")
        accepted.extend(rows)
    return accepted,pending


def panel(folder):
    root = folder/'null-panel'
    key = assign(folder/'fracture-null')
    if key!=json.loads((root/'key.json').read_text()):
        raise ValueError('panel changed')
    groups,files={},{}
    for i in range(0,len(key),5):
        stem = f'g{i:02}'
        group = key[i:i+5]
        groups[stem]=[r['code'] for r in group]
        supplied = json.loads((root/(stem+'.prompt')).read_text().split('\n',1)[1])
        if supplied!=[{k:r[k] for k in ('code','text','target')} for r in group]:
            raise ValueError("prompt records or masking changed")
        path=root/(stem+'.json')
        if path.exists():
            files[stem]=[dict(r,id=r['code']) for r in json.loads(path.read_text())]
    accepted,pending=verify(groups,files)
    flags={r['code']:r['flag'] for r in key}
    if any(r['verdict'] not in ('discordant','compatible','unclear') for r in accepted):
        raise ValueError('unexpected verdict')
    return Counter((flags[r['id']],r['verdict']) for r in accepted),pending


def trauma(folder):
    root = folder/'lineage-review'
    frozen = json.loads((root/'frozen.json').read_text())
    # Batch 8 was rebuilt after unrelated new XML changed the initial directory listing.
    groups={('fixed008' if i==8 else f'b{i:03}'):frozen[i:i+4] for i in range(0,len(frozen),4)}
    files={k:json.loads((root/(k+'.json')).read_text()) for k in groups if (root/(k+'.json')).exists()}
    return verify(groups,files)


if __name__=='__main__':
    folder=Path(sys.argv[1])
    print('panel verified',panel(folder))
    accepted,pending=trauma(folder)
    print('panel trauma accepted',len(accepted),'pending',len(pending))
