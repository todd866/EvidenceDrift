"""Measure the isolated high-HR point in three BMJ figures. Requires Pillow and Poppler."""
from hashlib import sha256
from math import exp, log
from pathlib import Path
from subprocess import run
from sys import argv
from tempfile import TemporaryDirectory
from PIL import Image

pdf, jpg = map(Path, argv[1:])
assert sha256(pdf.read_bytes()).hexdigest() == "1322036f31a18f10c3169fc30034c7dc4190ac9022187cb693eeba22d9c988fc"
assert sha256(jpg.read_bytes()).hexdigest() == "1fdfd7be2b2b89dece70e80849680e32bde16138beedec9390291b1e0976275a"

def point(path, box, x0, sx, y0, sy, absolute=False):
    im = Image.open(path).convert("RGB")
    left, top, right, bottom = box
    hits = []
    for x in range(left, right):
        for y in range(top, bottom):
            r,g,b = im.getpixel((x,y))
            if (r>190 and 85<g<205 and b<100 if path==jpg else r-max(g,b)>80):
                hits.append((x,y))
    x,y = [(min(t)+max(t))/2 for t in zip(*hits)]
    def response(offset):
        z = (x+offset-x0)/sx
        return z if absolute else exp(z)
    print(path.name, x,y, [round(response(i),5) for i in (-2,0,2)],
          [round(exp((y0-y+i)/sy),5) for i in (-2,0,2)])
    for control in (23/107,42/107):
        expected = 17/96-control if absolute else (17/96)/control
        assert (response(-2)<=expected<=response(2)) == (control==23/107)
    assert abs(y0-y-sy*log(2.05)) < 2

point(jpg,(70,88,690,107),357.5,243.5,159.5,88.1)
with TemporaryDirectory() as folder:
    base = Path(folder)
    run(["pdfimages","-f","17","-l","18","-png",str(pdf),str(base/"sur")],check=True)
    point(base/"sur-000.png",(110,116,870,155),379.5,1181,288.5,212.3,True)
    point(base/"sur-007.png",(110,104,810,151),399.5,220.8,269,198.1)
