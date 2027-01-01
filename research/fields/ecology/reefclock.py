"""Abdur. Table 2 coral sample ages in 100 years BP, Walter et al. (2000).
Manual transcription. Use the printed average for the repeated first sample.
"""
from statistics import mean, stdev

FOUR = (1181, 1240, 1190, 1259)
SEVEN = (1364,)
EXCLUDED = (1560,)  # AN-13, suspect U loss or calcite
USED = FOUR + SEVEN
FLAKES = {1, 4, 7, 10, 11, 12, 13}
BIFACES = {1, 4, 12}
DATED = {4, 7}


def envelope(ages, tolerance, recycling, delay):
    """Permitted tool deposition ages [young, old] for each paired proxy.
    Ages increase into the past. Recycling postpones coral burial.
    Delay is from deposition of tools until burial of coral.
    """
    if not ages or min(tolerance, recycling, delay) < 0:
        raise ValueError("need proxies and nonnegative offsets")
    return [(age - tolerance - recycling, age + tolerance + delay)
            for age in ages]


def minimum_span(windows):
    return max(0, max(lo for lo, _ in windows) - min(hi for _, hi in windows))


def report():
    print("Abdur North | sections with retained dates / named sections")
    for label, sites in [('flakes or blades', FLAKES), ('bifaces', BIFACES)]:
        print(label, len(sites & DATED), '/', len(sites))
    print("corals | n mean sample_SD (ka)")
    for name, ages in [('retained', USED), ('AN-4 only', FOUR),
                       ('AN-7 only', SEVEN), ('include AN-13', USED + EXCLUDED)]:
        sd = f'{stdev(ages)/10:.2f}' if len(ages) > 1 else 'NA'
        print(name, len(ages), f'{mean(ages)/10:.2f}', sd)
    print(f'equal section mean {mean([mean(FOUR), mean(SEVEN)])/10:.3f}')
    print('minimum tool deposition span (ka) | all proxies / AN-4 / one AN-4 plus AN-7 (min..max)')
    for err, rec, lag in [(0,0,0), (10,0,0), (10,0,50), (10,50,50),
                          (10,0,163), (20,50,50), (50,50,50)]:
        def span(ages):
            return minimum_span(envelope(ages, err, rec, lag))/10
        pairs = [span((a,) + SEVEN) for a in FOUR]
        print(f'±{err/10:g} recycle {rec/10:g} delay {lag/10:g} | '
              f'{span(USED):.1f} / {span(FOUR):.1f} / {min(pairs):.1f}..{max(pairs):.1f}')


    print("±1 delay 5, recycle 5 only at AN-4 or only at AN-7 (ka)")
    for r4, r7 in [(50, 0), (0, 50)]:
        windows = envelope(FOUR, 10, r4, 50) + envelope(SEVEN, 10, r7, 50)
        print(r4//10, r7//10, minimum_span(windows)/10)


if __name__ == '__main__':
    report()
