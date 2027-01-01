"""Check pinned source declarations, direct import lists and selected proof references."""
import hashlib
import json
import re
from urllib.request import urlopen

PIN = 'a2bbc6fd79ca59f967fa6599169d1e688ca75185'
ROOT = f'https://raw.githubusercontent.com/openai/math/{PIN}/lean/'
DIGESTS = {
    "389": "58e311a92a9b5e8e751e5e5de77d51dedc7b1d8f602e9cf4365cff8b0cc700af",
    "391": "71a66c114648c733b77346499c93c630b37450efe6ab64d8b83a6e6245698916",
    "GeneralizedRamanujan.json": "61e66447a58701a96e6c0381e3f983c4a3dfb1dbefd0d31c9de9b2f00db8214e",
    "NewtonianEntanglement.json": "3f0824afa9fe0e3496e0260296a47c17052c81331dafb0c49647a1e67d927325",
    "NewtonianSemiclassicalEscape.json": "eae200085e50328bc9ee526f2f9a9abf1f82caad75ecabc52b3fac9940b41381",
    "GeneralizedRamanujan.lean": "b5d0f473cce9b84d9894c9f76928e4e9be0cb47698721013b0c384c4da17aacc",
    "NewtonianEntanglement.lean": "03ef9dea4d8da05c90ea83b151fba499073dd036e6e0bfd9c0213a3e15ff2a8a",
    "NewtonianSemiclassicalEscape.lean": "20d396218d56cd9a336d6eb15e253550371ca5bbeb380a718d5f41614e2897f2",
    "GeneralizedRamanujan.sol": "6327f98b3e111ec277ef44e96a7a20221e1d536797fca5f9c5573c8debd3ba30",
    "NewtonianEntanglement.sol": "8224f0e35bd4b0d57427468a7ecb4ee8ff3f0bde3ebbf1e87816883643a5695d",
    "NewtonianSemiclassicalEscape.sol": "a52903c158e0b90fd58a6f2177b2f5372398eae0015f817ff28c81a22fc2f5b2",
}


def get(key, path):
    with urlopen(ROOT + path, timeout=45) as response:
        raw = response.read()
    if hashlib.sha256(raw).hexdigest() != DIGESTS[key]:
        raise ValueError(path)
    return raw.decode()


def signature(src, name):
    start = r'^theorem ' + re.escape(name) + r'\b(.*?):= by\b'
    hits = re.findall(start, src, re.M | re.S)
    if len(hits) != 1:
        raise ValueError(name)
    return ' '.join(hits[0].split())


cases = [
    ('389', 'GeneralizedRamanujan', ['Carta.exists_autRH', 'r.eigen', 'h.ramanujan']),
    ('391', 'NewtonianSemiclassicalEscape', ['Five.limitsDiagram']),
    ('391', 'NewtonianEntanglement', ['Example.entanglement.product', 'Example.gaussianPure']),
]
scopes = {i: get(i, 'docs/' + i + '.md') for i in ('389', '391')}
for family, name, refs in cases:
    base = 'ComparatorChallenges/' + name
    cfg = json.loads(get(name + '.json', base + '.json'))
    [full] = cfg['theorem_names']
    theorem = full.split('.')[-1]
    path = cfg['solution_module'].replace('.', '/') + '.lean'
    target = get(name + '.lean', base + '.lean')
    solution = get(name + '.sol', path)
    if base + '.lean' not in scopes[family] or cfg['challenge_module'] != base.replace('/', '.'):
        raise ValueError(base)
    if signature(target, theorem) != signature(solution, theorem):
        raise ValueError(full)
    if not all(ref in solution.split('theorem ' + theorem)[1] for ref in refs):
        raise ValueError(refs)
    print(full, 'signature match', path)
    print('direct imports', re.findall(r'^(?:public )?import (\S+)', solution, re.M))
    print('configured axioms', cfg['permitted_axioms'], 'references', refs)
