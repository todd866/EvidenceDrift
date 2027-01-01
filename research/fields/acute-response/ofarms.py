"""OurFutures Mental Health aggregate replay, no participant data."""
from hashlib import sha256
from urllib.request import urlopen
from sys import argv

if '--source' in argv:
    for file, digest in [
        ('PMC12702296.1.xml', '4bd18d9b98e64f766512cbb6d639347b77a32d23234c2f9c6e9d1c90583ef6e8'),
        ('gr1.jpg', 'cc6c9bbc2dcffa82fd0d6dd721a1ab68154bd68602fa808b1ad0a8af9e841762'),
        ('mmc1.pdf', '6b0e997a58258253e936e98d59c90e9db37dbbb873b6d53be213252a4f8abea0')]:
        data = urlopen('https://pmc-oa-opendata.s3.amazonaws.com/PMC12702296.1/'+file, timeout=45).read()
        assert sha256(data).hexdigest() == digest

# Figure 1. Student counts in the school allocation boxes.
for allocated, withdrawn, unassessed, baseline, final in [
    (670,102,71,497,274), (1272,890,95,287,157)]:
    assert allocated-withdrawn-unassessed == baseline
    print('baseline / allocated, final / baseline', baseline/allocated, final/baseline)
assert 670+1272-1785 == 157
assert 497+287 == 784 and 793-784 == 9
assert 274+157 == 431

# Table 1 and supplementary Table 5, in hundredths. Intervention then control,
# baseline followed by month three within arm. Table 2 coefficient and p.
outcomes = [
    ('Knowledge', (700,830,657,758), (714,813,686,756), 30, .34),
    ('Depression', (662,627,872,789), (812,676,809,767), -94, .055),
    ('Anxiety', (556,535,751,676), (689,568,684,668), -105, .024)]


def change(row):
    a,b,c,d = row
    return (b-a)-(d-c)


for name, raw, marginal, coefficient, p in outcomes:
    assert abs(change(marginal)-coefficient) <= 2
    print(name, 'observed, fitted, reported', change(raw)/100, change(marginal)/100, coefficient/100)
running = 0
for rank, (name, *_, p) in enumerate(sorted(outcomes, key=lambda x:x[-1])):
    running = min(1, max(running, (3-rank)*p))
    print(name, 'Holm sensitivity', round(running, 3))
