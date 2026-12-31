"""GAO-22-105165 plus a synthetic fixed-quota ranking, no personal data."""
print('repeat share',252420/351234,'appearances per person',351234/98814)
print('both / either',29364/(98814+94342-29364))
print('no prior flag',74888/98814,'no flag during review',69450/98814)

# Two sites with 336,000 eligible each, remaining low scores implicit.
# Both rankings put 333 people per site first. 39 per site have an event.
core=[(s,i) for s in 'AB' for i in range(333)]
fringe=[(s,i) for s in 'AB' for i in range(333,345)]
events={(s,i) for s in 'AB' for i in range(39)}
events.update(('A',i) for i in range(339,344))
events.update(('B',i) for i in range(333,336))
def ranking(a,b):
    first=[('A',i) for i in a]+[('B',i) for i in b]
    return core+first+[x for x in fringe if x not in first]

old=ranking(range(333,339),range(333,336))
new=ranking([339,340,344,341,342,343],range(336,339))
assert set(old)==set(new) and len(set(old))==len(old)==len(new)
for rank,expected in [(old,(78,81)),(new,(83,80))]:
    global_list=set(rank[:672])
    local={x for s in 'AB' for x in [z for z in rank if z[0]==s][:336]}
    assert len(local)==len(global_list)==672 and len(global_list-local)==3
    hits=len(global_list&events),len(local&events)
    assert hits==expected
    print('global and local hits',hits)
