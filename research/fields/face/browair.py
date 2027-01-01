"""One CT. Compare selective packing of low-signal and remaining depth lines."""
import numpy as np
from browpairs import data, solve, variants


def pockets(slab,base,low,run):
    # Require retained bone both before and after a contiguous dark run.
    inside = (np.maximum.accumulate(base,axis=1) &
              np.maximum.accumulate(base[:,::-1],axis=1)[:,::-1])
    dark = inside & ~base & (slab<low)
    return np.lib.stride_tricks.sliding_window_view(dark,run,axis=1).all(-1).any(1)


def operator(mask,inset):
    return solve(mask,inset,list(range(4,74)),half=0)


def patches(ops,flag,half):
    # Equal weight on the two depth lines adjacent to each node in x and z.
    centers = np.r_[10:35,67:42:-1]
    pool = (abs(centers[:,None]-np.arange(4,74))<=half).astype(float)
    pool /= pool.sum(1,keepdims=True)
    corners = sum(flag[x:x+70,z:z+5].astype(int) for x in (3,4) for z in (1,2))
    overlap = pool @ corners.mean(1)/4
    depth = pool @ ops[0][0]/5
    response = np.array([np.sum((pool@c)*pool,axis=1) for _,c in ops])
    return depth,overlap,response


def evaluate(slab,cut,low,run,inset,halfwidths,cache):
    base,packed = variants(slab>cut)
    flag = pockets(slab,base,low,run)
    masks = [base,np.where(flag[:,None,:],packed,base),
             np.where(flag[:,None,:],base,packed),packed]
    for mask in masks:
        assert np.array_equal(mask.sum(1),base.sum(1))
        assert np.array_equal(mask.argmax(1),base.argmax(1))
    ops = []
    for mask in masks:
        key = (inset,mask.tobytes())
        if key not in cache:
            cache[key] = operator(mask,inset)
        ops.append(cache[key])
    changed = (base!=packed).any(1)
    print("changed lines, moved voxels flagged/other",int(changed.sum()),
          *(int(((base!=packed)&group[:,None,:]).sum()//2) for group in (flag,~flag)))
    for d,_ in ops:
        np.testing.assert_array_equal(d,ops[0][0])
    for h in halfwidths:
        depth,overlap,r = patches(ops,flag,h)
        def diff(v):
            return v[:25]-v[25:]
        gap = diff(overlap)
        lead = -diff(depth)
        c,d,e,f = r
        # Compare measured compliance with each counterfactual.
        print(cut,low,run,inset,2*h+1,int(flag.sum()),
              *(int(sum(v)) for v in (lead>1e-8,gap>1e-8,gap< -1e-8,
                lead*gap>1e-8,(lead-.04*(77-2*np.arange(10,35)))*gap>1e-8,
                gap*diff(c)>1e-10,d>c,e>c,f>c,abs(d-c)>abs(e-c))),
              *(f"{v:.3f}" for v in (100*np.median(d/c-1),100*np.median(e/c-1),
                 100*np.median(f/c-1),100*np.max(abs((f-d-e+c)/c)))))


def report(slab):
    print("cut low run inset width flagged lower_x_leads lower_x_more lower_x_less "
          "leader_more tilted_leader_more softer_more softer_after_flagged/other/all "
          "flagged_abs_larger median_change_pct_flagged/other/all max_abs_interaction_pct")
    cache = {}
    evaluate(slab,1500,500,3,1,[2,4,6],cache)
    for args in [(1300,500,3,1),(1700,500,3,1),(1500,250,3,1),
                 (1500,750,3,1),(1500,500,5,1),(1500,500,3,3)]:
        evaluate(slab,*args,[4],cache)


if __name__ == "__main__":
    report(data())
