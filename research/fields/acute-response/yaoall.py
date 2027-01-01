"""Exact synthetic certificate for Yao et al. Table 2, Python 3.11+.
Inputs are a public table and synthetic coefficients, never patient data.
"""

from fractions import Fraction as F
from hashlib import sha256
from urllib.request import urlopen
from pathlib import Path
import html, re, json


def targets():
    p = Path("PMC5527481.source")
    s = (
        p.read_text()
        if p.exists()
        else urlopen("https://pmc.ncbi.nlm.nih.gov/articles/PMC5527481/", timeout=45)
        .read()
        .decode()
    )
    table = re.findall(r"<table\b.*?</table>", s, re.S)[1]
    rows = []
    for tr in re.findall(r"<tr\b.*?</tr>", table, re.S):
        cells = [
            " ".join(html.unescape(re.sub("<[^>]*>", " ", v)).split())
            for v in re.findall(r"<t[hd]\b[^>]*>(.*?)</t[hd]>", tr, re.S)
        ]
        if len(cells) > 1 and cells[1].isdigit():
            rows.append(
                [
                    int(cells[1]),
                    [
                        [x.replace(" ", "") for x in v.split("±")]
                        for v in cells
                        if "±" in v
                    ],
                ]
            )
    groups = [rows[i : i + 2] for i in range(0, len(rows), 2)]
    if (
        sha256(json.dumps(groups).encode()).hexdigest()
        != "5628a1d94928c847043369d6504973f708d901cef0d540e21e6f168b1c5c163c"
    ):
        raise ValueError("Table 2 source or extraction changed")
    return groups


def kernel(weights, pivots, seed):
    # Eliminate 14 pivot coordinates to enforce zero weighted sums exactly.
    z = [F(int(a), 10**9) for a in seed.split()]
    assert len(z) == 102 and len(weights) == len(pivots) == 14
    mat = [
        [F(r[i]) for i in pivots] + [sum(a * b for a, b in zip(r, z))] for r in weights
    ]
    for i in range(14):
        j = next(j for j in range(i, 14) if mat[j][i])
        mat[i], mat[j] = mat[j], mat[i]
        v = mat[i][i]
        mat[i] = [a / v for a in mat[i]]
        for j, l in enumerate(mat):
            if j != i and l[i]:
                mat[j] = [a - l[i] * b for a, b in zip(l, mat[i])]
    for i, r in zip(pivots, mat):
        z[i] -= r[-1]
    return z


# Synthetic membership bitsets, low bit first. No observed records.
masks = [
    0x3FFFF97FBEFFFFAFEFDEAF7EBF,
    0x32D77DDFEBFCFB3AC77F76F943,
    0x3FFF7FFF75F7FFFFFFFFEFF7FE,
    0x2530A4201483A480DA0C0BB2BF,
    0x1FFFEFDFF3FEBBFFF23FFEEDF7,
    0x9542DCED3602522073E1C441,
    0x335EECE5DD48FF57DCBF73B49E,
    0x1001600A9A02553C4C05888208,
    0xFA1A2607FC3D629EE95ABB3BE,
    0x279DFF73BF57FFB1EBA6B7EBDE,
    0x37DFBDDBF7FDFEB7FF3EF5F61E,
    0xAA00008263403402342248CC1,
    0x27FFDF9FFDFCAC961F7AB5F57B,
]

B = [[(m >> i) & 1 for i in range(102)] for m in masks] + [[1] * 102]
h = kernel(
    B,
    [15, 5, 32, 67, 100, 0, 37, 87, 70, 17, 46, 16, 14, 9],
    """
0 69086923 -84627 -45923237 2362007 0 345869536 3214391 53076143 0 39036993 66737098
9868201 -18176029 0 0 0 0 -83862378 -24256587 -181674210 25750504 193610122 857556
-380837626 -71272117 -473401 21666920 74935577 -51300247 -177341358 -64729 0 4170417
7510101 142642626 10544773 0 -473401 1053144 1535369 260883852 -10841 -19291583
-67698027 -4712912 0 2653618 134992290 11815080 -49883188 -10198543 -3148222 3659328
1173880 -47149979 1176091 794686 26619744 -31729717 -51797650 38949665 -25923864 529
-72140517 -2489851 -33223502 0 9490274 -99986658 0 -273913993 -70311447 30083599
-196015195 23243912 40980811 49934 -116920169 49494674 37867770 65554259 2846290
-90625723 -95409580 54903344 31996051 0 13109235 13055485 91022730 -16354959
-17722116 -31481236 13055485 -38374295 -122776942 63328569 -11188 2511040 0 6130457
""",
)
D = [[u * v for u, v in zip(row, h)] for row in B]
c = kernel(
    D,
    [24, 6, 67, 41, 87, 71, 48, 20, 35, 78, 30, 22, 46, 74],
    """
104285484 2514560786 2128777 3448499414 2384031 79874818 0 7408102 213309344 221370
123569044 180698337 13940462 80005388 299729026 2002187259 9232763 1816791 418550917
24699269 0 748513455 0 3882195 0 417570816 631974 22109500 661501740 65323966 0
284631 153672799 149784520 27828860 0 31730376 5908355 631974 2985674 2642685 0
1871848 19322321 152709600 339778697 0 2788782 0 235094112 3425288410 20717349
3509551 4374474 2717147 2893335521 1192336 1263083 126288894 224353805 979739804
148351859 1297624255 659990 301633367 27065985 2182552328 0 2391780019 1122866543
774960636 0 150899556 253700437 0 83615747 475264806 409348 0 698479971 122931813
363484260 3264406 202767682 689948790 1083780964 124714725 0 154202000 17966517
1370374434 67228644 2445543646 95483263 17966517 280965004 1789057561 1227895997
22138 5121290 453000371 2661959247
""",
)
x = kernel(
    D,
    [24, 6, 67, 41, 87, 71, 48, 20, 35, 78, 30, 22, 46, 74],
    """
461103293 5111304 110744708 109774968 259479441 458057885 0 31212444 1485944742
138151003 450769438 49873635 671296812 1517856747 540746197 43007859 684035926
1314603233 103417890 29699520 0 610942279 0 74510997 0 33193037 336823332 231165
30500 12633 0 58967498 263605459 350107588 77388684 0 146479062 1889320830 57568380
220907869 2237950861 0 8493894 1930708829 10221 153389427 0 356583838 0 9941419
395924775 40964885 120065222 84204383 61377604 1246132187 715488719 22402 176142265
1880582 30977152 306409761 336191977 360128614 643600291 12087963 308607005 0
154820378 782910921 11773 0 320572726 723511056 0 50767 18172251 915563714 0 24907
266110520 488285268 11519 1530320494 12103 10453 979354370 0 133742609 104547187
11424 256689343 164589745 237382296 87964787 584206145 272833166 2155066875 313936747
144035481 60481285 32842313
""",
)


def moments(ids, y):
    return tuple(
        sum(f(x[i], y[i]) for i in ids)
        for f in (
            lambda a, b: a,
            lambda a, b: b,
            lambda a, b: a * a,
            lambda a, b: b * b,
            lambda a, b: a * b,
        )
    )


def verify():
    if not __debug__:
        raise ValueError("Run with assertions enabled")
    g = targets()
    assert len(g) == len(masks) == 13
    ys = [[u + sign * v for u, v in zip(c, h)] for sign in (1, -1)]
    assert min(x + ys[0] + ys[1]) > 0
    for j, split in enumerate(g):
        for side, (n, values) in enumerate(split):
            ids = [i for i in range(102) if B[j][i] == 1 - side]
            assert len(ids) == n
            a = moments(ids, ys[0])
            assert a == moments(ids, ys[1])
            for k, (mu, se) in enumerate(values):
                m, r = F(mu), F(se)
                d = F(1, 2000)
                assert abs(a[k] / n - m) < d
                assert (
                    (r - d) ** 2
                    < (a[k + 2] - a[k] ** 2 / n) / (n * (n - 1))
                    < (r + d) ** 2
                )
    print(
        "26 subgroup sizes, 52 means and 52 standard errors match. All five sums identical per group."
    )
    vi = [i for i in range(102) if not B[9][i]]
    both = [i for i in vi if not B[10][i]]
    only = [i for i in vi if B[10][i]]
    assert (len(both), len(only)) == (10, 18)
    for y, sign in zip(ys, [-1, 1]):
        m1 = sum(y[i] for i in both) / 10
        m0 = sum(y[i] for i in only) / 18
        assert (m1 - m0) * sign > F(15, 100)
        print("both, VI alone, difference", float(m1), float(m0), float(m1 - m0))


if __name__ == "__main__":
    verify()


def rank_lower_bound(rows):
    # A nonzero minor modulo a prime is nonzero over the rationals.
    p = 1000000007
    basis = {}
    for row in rows:
        v = [a.numerator * pow(a.denominator, -1, p) % p for a in row]
        for i, a in enumerate(v):
            if not a:
                continue
            if i in basis:
                v = [(z - a * b) % p for z, b in zip(v, basis[i])]
            else:
                inv = pow(a, -1, p)
                basis[i] = [z * inv % p for z in v]
                break
    return len(basis)


if __name__ == "__main__":
    joint = [(1 - u) * (1 - v) for u, v in zip(B[9], B[10])]
    for sign in (1, -1):
        y = [u + sign * v for u, v in zip(c, h)]
        J = (
            B
            + [[2 * u * v for u, v in zip(y, row)] for row in B]
            + [[u * v for u, v in zip(x, row)] for row in B]
        )
        print(
            "Jacobian rank lower bounds",
            rank_lower_bound(J),
            rank_lower_bound(J + [joint]),
        )
        assert rank_lower_bound(J) == 42 and rank_lower_bound(J + [joint]) == 43
        zero = [0] * 102
        separate = [
            row + zero for row in B + [[2 * u * v for u, v in zip(x, row)] for row in B]
        ] + [zero + row for row in J[:28]]
        together = separate + [
            [u * v for u, v in zip(y, row)] + [u * v for u, v in zip(x, row)]
            for row in B
        ]
        for jac in [separate, together]:
            r = rank_lower_bound(jac)
            assert r == len(jac) and rank_lower_bound(jac + [zero + joint]) == r + 1
            print("both markers varying, rank, dimension", r, 204 - r)
