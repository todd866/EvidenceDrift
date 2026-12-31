"""Silva et al., supplement Tables 3s and 4s. Units of .001."""
import numpy as np

edges = np.array([
    [0, 191, 24, 0, 0, 0, 0, 0, 0, 93, -394, -240, 0],
    [191, 0, 187, 235, 158, 52, -162, 0, 83, 130, 0, -190, -93],
    [24, 187, 0, 58, 148, 0, 0, -44, 53, 0, 0, -5, 0],
    [0, 235, 58, 0, 157, 0, -71, 0, 18, 0, 0, -20, -158],
    [0, 158, 148, 157, 0, 148, 0, 0, 47, 0, 0, 0, 0],
    [0, 52, 0, 0, 148, 0, 0, 0, 100, 0, 0, 0, 0],
    [0, -162, 0, -71, 0, 0, 0, 167, -41, 0, 21, 111, 323],
    [0, 0, -44, 0, 0, 0, 167, 0, 0, 0, 0, 277, 133],
    [0, 83, 53, 18, 47, 100, -41, 0, 0, 137, -81, 0, 0],
    [93, 130, 0, 0, 0, 0, 0, 0, 137, 0, -76, -67, 0],
    [-394, 0, 0, 0, 0, 0, 21, 0, -81, -76, 0, 64, 0],
    [-240, -190, -5, -20, 0, 0, 111, 277, 0, -67, 64, 0, 85],
    [0, -93, 0, -158, 0, 0, 323, 133, 0, 0, 0, 85, 0],
])
centrality = np.array([
    [943, -327],
    [1479, 590],
    [519, 421],
    [716, 219],
    [658, 658],
    [299, 299],
    [896, 349],
    [621, 533],
    [559, 316],
    [504, 216],
    [637, -466],
    [1060, 15],
    [792, 291],
])
names = "physical separation environment fear fairness effectiveness informal formal involvement satisfaction ANQ".split()
assert np.array_equal(edges, edges.T) and not edges.diagonal().any()
assert np.count_nonzero(edges) == 80
assert np.max(abs(np.c_[abs(edges).sum(1), edges.sum(1)] - centrality)) <= 2

def normalize(m):
    sd = np.sqrt(m.diagonal())
    return m / np.outer(sd, sd)

def implied(w):
    k = np.eye(13) - w
    np.linalg.cholesky(k)
    return normalize(np.linalg.inv(k))

def project(r, weight):
    p = np.eye(13)[1:]
    p[0, :2] = weight, 1-weight
    return -normalize(np.linalg.inv(p @ r @ p.T))[0, 1:]

def winner(r, w):
    return names[np.argmax(abs(project(r, w)))]

def changes(r):
    last = winner(r, 0)
    result = [last]
    for i in range(1, 101):
        lo, hi = (i-1)/100, i/100
        new = winner(r, hi)
        if new == last:
            continue
        for _ in range(30):
            mid = (lo+hi)/2
            if winner(r, mid) == last:
                lo = mid
            else:
                hi = mid
        result.extend([hi, new])
        last = new
    return result

r = implied(edges/1000)
np.testing.assert_allclose(normalize(np.linalg.inv(r)), np.eye(13)-edges/1000, atol=1e-12)
print('implied correlation', r[0,1], changes(r))
for weight in [0,.1,.25,.5,.75,1]:
    vals = project(r, weight)
    print(weight, winner(r, weight), vals[[1,8,9]].round(4))
rng = np.random.default_rng(569)
baseline = changes(r)[::2]
assert baseline == ["satisfaction", "involvement"]
reps = []
for _ in range(500):
    delta = np.triu(rng.uniform(-.5,.5,edges.shape) * (edges != 0), 1)
    result = changes(implied((edges+delta+delta.T)/1000))
    assert result[::2] == baseline
    reps.append(result[1::2])
print('rounding stress ranges', np.min(reps,axis=0), np.max(reps,axis=0))

# Independent Schur complement calculation after dropping admission.
a, b, x = edges[0,1], edges[0,2:], edges[1,2:]
direct = (1000*x+a*b)/np.sqrt((10**6-a*a)*(10**6-b*b))
np.testing.assert_allclose(project(r,0),direct,atol=1e-12)
assert names[np.argmax(abs(x))] == 'separation'
print('original and reduced', list(zip(names,x.tolist(),direct.round(4).tolist())))
