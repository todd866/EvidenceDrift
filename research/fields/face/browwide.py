"""Free elastic response of the largest connected Halle bone component."""
import ctypes as ct
import sys
import numpy as np
from scipy.ndimage import label
from browsecond import strip, reduce_scan
from browproject import CORNERS, SPACING, strain, material, principal

CENTRE = np.array([72,0,34])


CROPS = {'ends':(26,119,30,38), 'above':(34,111,22,38),
         'below':(34,111,30,46), 'both':(34,111,22,46),
         'frame':(26,119,22,46)}


def geometry(counts,domain):
    raw = counts[:,::-1,::-1]>=512
    old = strip(counts,52,512)
    base = np.zeros_like(raw)
    base[34:111,:56,30:38] = old
    if domain == 'strip':
        return base
    if domain != 'full':
        lo,hi,b,t = CROPS[domain]
        cropped = np.zeros_like(raw)
        cropped[lo:hi,:56,b:t] = raw[lo:hi,:56,b:t]
        raw = cropped
    groups,_ = label(raw)
    full = groups == 1+np.bincount(groups.ravel())[1:].argmax()
    assert np.all(full[base])
    np.testing.assert_array_equal(full[68:76,:56,32:36],base[68:76,:56,32:36])
    return full


def shape(nodes,amount,taper):
    x,y,z = (nodes-CENTRE).T
    # Retain exact strip profile in the central area. Taper the outer tails.
    width = np.clip((24-abs(x))/6,0,1)
    height = np.clip((4+taper-abs(z))/taper,0,1)
    return -amount*np.exp(-.5*(x/8)**2)*width*height*(y<50)


def operators(at,offset):
    b = strain(at,SPACING)
    g = np.array([b[i,i::3] for i in range(3)])
    # y' = y + s(x,z). Require the same shift along each depth edge.
    np.testing.assert_array_equal(offset[:,[0,1,4,5]],offset[:,[2,3,6,7]])
    slopes = offset@g.T
    grad = g[None,:,:]-slopes[:,:,None]*g[1]
    out = np.zeros((len(offset),6,24))
    for i,j in enumerate((1,2,0)):
        out[:,i,i::3] = grad[:,i]
        out[:,i+3,i::3] = grad[:,j]
        out[:,i+3,j::3] = grad[:,i]
    return out


def templates(elements,delta,n):
    offsets,key = np.unique(delta[elements],axis=0,return_inverse=True)
    bricks = np.zeros((len(offsets)+1,24,24))
    for at in (2*CORNERS-1)/np.sqrt(3):
        b = operators(at,offsets)
        bricks[1:] += b.transpose(0,2,1)@material()@b*np.prod(SPACING)/8
    incidence = np.zeros((n,8),np.int32)
    incidence[elements,np.arange(8)] = key[:,None]+1
    patterns,index = np.unique(incidence,axis=0,return_inverse=True)
    blocks = np.zeros((len(patterns),27,3,3))
    links = np.zeros((n,27),np.int32)
    for i in range(8):
        for j in range(8):
            slot = int((CORNERS[j]-CORNERS[i]+1)@[9,3,1])
            links[elements[:,i],slot] = elements[:,j]
            blocks[:,slot] += bricks[patterns[:,i],3*i:3*i+3,3*j:3*j+3]
    return index.astype(np.int32),links,blocks


def action(model,u,old,scale):
    index,links,blocks = model
    advance(len(index),index,links,blocks,scale,u,old)


def load(path):
    global advance
    advance = ct.CDLL(path).advance
    def ptr(t):
        return np.ctypeslib.ndpointer(dtype=t,flags='C_CONTIGUOUS')
    advance.argtypes = [ct.c_int,ptr(np.int32),ptr(np.int32)]+[ptr(np.float64)]*4
    advance.restype = None


def prepare(mask,amount,taper):
    cells = np.argwhere(mask)
    nodes,inverse = np.unique((cells[:,None,:]+CORNERS).reshape(-1,3),axis=0,return_inverse=True)
    elements = inverse.reshape(-1,8)
    delta = shape(nodes,amount,taper)
    model = templates(elements,delta,len(nodes))
    mass = np.bincount(inverse)*np.prod(SPACING)/8
    points = nodes*SPACING
    points[:,1] += delta
    for axis in np.eye(3):
        u = np.ascontiguousarray(np.cross(axis,points))
        out = 2*u
        action(model,u,out,np.ones_like(mass))
        assert np.max(abs(out)) < 1e-10
    x,y,z = nodes.T
    front = np.full((144,88),213)
    np.minimum.at(front,(x,z),y)
    face = np.flatnonzero((y==front[x,z])&(abs(x-72)<=4)&(abs(z-34)<=2))
    assert len(face)==45
    x,y,z = cells.T
    patch = (abs(x+.5-72)<=4)&(abs(z+.5-34)<=2)
    rear = 55-mask[:,:56,:][:,::-1,:].argmax(1)
    ids = np.r_[np.where(patch&(y==mask.argmax(1)[x,z]))[0],
                np.where(patch&(y==rear[x,z]))[0]]
    assert len(ids)==64
    active = elements[ids]
    B = operators(np.zeros(3),delta[active])
    depth = points[face,1]
    return model,mass,face,depth-depth.min(),active,B


def simulate(prepared,h,end=200,observe=None):
    model,mass,face,gaps,active,B = prepared
    upper = np.abs(model[2]).sum((1,3)).max(1)[model[0]]
    assert h*h*(max(upper/mass)+16/(45*mass.min()))<4
    m = 250.
    scale = h*h/mass
    u = np.zeros((len(mass),3))
    old = u.copy()
    pos,prev = 0.,-h/np.sqrt(m)
    peak = np.zeros(64)
    force_max = 0.
    history = []
    for i in range(round(end/h)+1):
        if observe is not None:
            observe(i,u)
        loads = (8/45)*np.maximum(0.,pos-gaps-u[face,1])
        force = loads.sum()
        force_max = max(force_max,force)
        e = np.einsum('ijk,ik->ij',B,u[active].reshape(-1,24))
        peak = np.maximum(peak,principal(e)[:,0])
        if i and i%round(50/h)==0:
            history.append(np.quantile(peak[32:],.95))
        if i==round(end/h):
            break
        prev,pos = pos,2*pos-prev-h*h*force/m
        action(model,u,old,scale)
        old[face,1] += loads*scale[face]
        old,u = u,old
    speed = (pos-prev)/h
    v = (u-old)/h
    impulse = np.sqrt(m)-m*speed
    np.testing.assert_allclose((mass[:,None]*v).sum(0),[0,impulse,0],atol=1e-8,rtol=0)
    negku = 2*u
    action(model,u,negku,np.ones_like(mass))
    energy = m*speed**2+np.sum(mass[:,None]*v**2)-np.sum(old*negku)
    energy += loads@np.maximum(0.,prev-gaps-old[face,1])
    return [force_max,impulse,force,abs(energy-1),np.quantile(peak[:32],.95),
            max(peak[32:]),*history]


if __name__ == '__main__':
    load(sys.argv[1])
    counts = reduce_scan(sys.argv[2])
    if len(sys.argv)>3:
        np.save(sys.argv[3],counts,allow_pickle=False)
    print('domain bricks nodes shift taper step force impulse last gap front maxRear rear50 rear100 rear150 rear200')
    for domain in ('strip',*CROPS,'full'):
        mask = geometry(counts,domain)
        for amount,taper in [(0,8),(3,8)]+([(3,4),(3,12)] if domain=='full' else []):
            prepared = prepare(mask,amount,taper)
            for h in ((.2,.1,.05) if domain=='full' and taper==8 else (.2,.1)):
                vals = simulate(prepared,h)
                print(domain,mask.sum(),len(prepared[1]),amount,taper,h,*(f'{v:.8f}' for v in vals),flush=True)
