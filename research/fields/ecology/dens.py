"""Measure six summary plots and three detail rows, without saving images."""
import sys
from math import comb
from statistics import median

import pymupdf as pdf

LAYERS = "4A 4B 4C 4D 5A 5B 5C".split()
N = (77, 40, 89, 75, 104, 74, 264)  # captions 167–173


def render(doc, number):
    page = doc[number - 1]
    return page.get_pixmap(matrix=pdf.Matrix(*(2 * [800 / page.rect.width])))


def green(pic, y, left, right, scale):
    def end(row):
        hits = []
        for x in range(left, right):
            r, g, b = pic.pixel(x, row)
            if g > r + 35 and g > b + 20:
                hits.append(x)
        return max(hits) + 1 if len(hits) >= 5 else left
    return scale * (median(end(j) for j in range(y-2, y+3)) - left) / (right-left)


def black(pic, x, top, base, scale):
    def start(col):
        return next((y for y in range(top, base-2) if max(pic.pixel(col, y)) < 100), base)
    return scale * (base - median(start(j) for j in range(x-2, x+3))) / (base-top)


def read(article, book):
    a = render(article, 41)
    b = render(book, 248)
    c = render(book, 249)
    # Axis endpoints and category centres read by hand at width 800.
    for i, layer in enumerate(LAYERS):
        x = round(500 + i * 36.3)
        yield layer, (
            black(a, round(146 + i*36.8), 73, 307, 20),
            green(c, round(652 + i*24.5), 119, 383, 20),
            black(a, x, 73, 322, 30),
            green(c, round(354 + i*24.5), 120, 383, 30),
            black(a, x, 405, 653, 60),
            green(b, round(673 + i*24.5), 447, 714, 6))


def tail(total, pool, marked, inside):
    return sum(comb(pool, k)*comb(total-pool, marked-k)
               for k in range(inside, min(pool, marked)+1)) / comb(total, marked)


def bounds(n, cuts, teeth):
    return max(0, cuts+teeth-n), min(cuts, teeth)


def later(doc):
    # Fig S7. Origin x about 2.5 px, 10 percentage points per 93.5 px.
    m = doc[11].get_pixmap(matrix=pdf.Matrix(4,4), clip=pdf.Rect(216,220,310,310))
    def bar(y,j):
        def edge(row):
            def hit(x):
                rgb = m.pixel(x,row)
                return rgb[j] - max(rgb[1],rgb[2-j]) > 70
            return max(x for x in range(m.width) if hit(x))
        return (median(edge(y+k) for k in (-1,0,1))+1-2.5)/9.35
    for i, n in enumerate((1188,393,301,901)):
        yield ("4","5A","5B","5C")[i], n, bar(39+78*i,0), bar(61+78*i,2)


def main(article, book, supplement):
    rows = list(read(article, book))
    print("Layer n   cut37/176   percussion38/175   tooth39/174  (%)")
    for (_, values), layer, n in zip(rows, LAYERS, N, strict=True):
        print(layer, n, *(f"{v:.2f}" for v in values))
    for j in (0, 2):
        print("max control gap (pp)", round(max(abs(v[j]-v[j+1]) for _, v in rows), 2))
    print("Detail tooth rows 167,172,173 (%)")
    for page, y, left, right, scale in [(244,390,352,713,18), (247,895,335,714,35),
                                        (248,392,332,714,40)]:
        print(page, round(green(render(book,page), y, left,right,scale), 2))
    print("S7 layer n cut tooth (%)")
    for layer,n,cut,tooth in later(supplement):
        print(layer,n,round(cut,2),round(tooth,2))
    pool = sum(N[-2:])
    for (_, v), n in zip(rows[-2:], N[-2:]):
        print("tooth ratio", round(v[4]/v[5], 2))
        cuts = round(v[1]*n/100)
        for t in (v[5], v[4]):
            teeth = round(t*n/100)
            print("illustrative n cuts teeth joint range", n, cuts, teeth, bounds(n,cuts,teeth))
    for extra in (0,4):
        print("16 of", 16+extra, "in",pool,"of",sum(N),f"{tail(sum(N),pool,16+extra,16):.7g}")
    for k in (2,4,8,16):
        print("all episodes in pool, independent equal per-fragment opportunity", k,
              f"{(pool/sum(N))**k:.7g}")


if __name__ == "__main__":
    with pdf.open(sys.argv[1]) as article, pdf.open(sys.argv[2]) as book, pdf.open(sys.argv[3]) as sup:
        main(article, book, sup)
