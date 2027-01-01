"""Changes at matched step and extent, relative to each unmodified shape."""
import sys
import numpy as np


def read(path):
    rows = {}
    with open(path) as f:
        next(f)
        next(f)
        for line in f:
            name,bricks,nodes,amount,taper,h,*metrics = line.split()
            key = name,int(amount),int(taper),float(h)
            assert key not in rows
            rows[key] = np.array([bricks,nodes,*metrics],float)
    return rows


def compare(rows):
    for (name,amount,taper,h),v in rows.items():
        if amount:
            ref = rows[name,0,8,h]
            which = [2,3,6,7,8,9,10,11]
            yield (name,taper,h),100*(v[which]/ref[which]-1)


if __name__ == '__main__':
    rows = read(sys.argv[1])
    print('domain taper step pctForce pctImpulse pctFront pctMaxRear pctRear50 pctRear100 pctRear150 pctRear200')
    for key,v in compare(rows):
        print(*key,*(f'{x:.4f}' for x in v))
