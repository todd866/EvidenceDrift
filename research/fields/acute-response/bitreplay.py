"""Numerical replay of the released BITES RGBSG example, beside rgbinput.py."""

from contextlib import redirect_stdout
from io import StringIO, BytesIO
from zipfile import ZipFile
import numpy as np
from scipy.stats import logrank, CensoredData

with redirect_stdout(StringIO()):
    from rgbinput import X, Z, G, t, e, u, v, load
base = "https://raw.githubusercontent.com/sschrod/BITES/2e176a4e651931bedf8bb96e6d99c16adc2729c2/"
b = load(
    "rgcheckpoint",
    base + "examples/example_results/BITES_RGBSG/DEFAULT/checkpoint_000307/checkpoint",
    "6479b4fd891fbd40a4d63c828325a72751bce276b4874dfa573562177659c819",
)
# Read only known numerical tensor storage from this hash-pinned ZIP.
with ZipFile(BytesIO(b)) as f:
    weights = {
        i: np.frombuffer(f.read("archive/data/" + str(i)), dtype="<f4").astype(float)
        for i in range(25)
        if i not in (6, 15, 23)
    }


def forward(x, arm):
    def block(x, i):
        w, b, g, a, mu, var = [weights[k] for k in range(i, i + 6)]
        return (np.maximum(x @ w.reshape(len(b), -1).T + b, 0) - mu) * g / np.sqrt(
            var + 1e-5
        ) + a

    shared = block(x, 0) @ weights[7].reshape(5, 7).T + weights[8]
    return block(shared, 9 + 8 * arm) @ weights[16 + 8 * arm]


def design(x, scaler):
    z = x[:, [4, 3, 5, 6]]
    ref = scaler[:, [4, 3, 5, 6]]
    return np.column_stack(
        (
            (z - ref.mean(0)) / ref.std(0),
            np.eye(2)[x[:, 2].astype(int)],
            np.eye(3)[x[:, 1].astype(int)],
        )
    )


def baseline(arm):
    mask = X[:, 0] == arm
    scores = np.exp(forward(design(X, X)[mask], arm))
    times, inv = np.unique(t[mask], return_inverse=True)
    at_risk = np.cumsum(np.bincount(inv, weights=scores)[::-1])[::-1]
    return times, np.cumsum(np.bincount(inv, weights=e[mask]) / at_risk)


haz = [baseline(i) for i in (0, 1)]


def predict(x):
    out = []
    for i, (times, curve) in enumerate(haz):
        surv = np.exp(-np.outer(np.exp(forward(x, i)), curve))
        out.append(times[np.argmin(abs(surv - 0.5), axis=1)])
    return out[1] - out[0]


def evaluate(diff):
    a = (diff > 0) == Z[:, 0]
    b = (diff < 0) == Z[:, 0]

    def data(mask):
        return CensoredData.right_censored(u[mask], ~v[mask])

    assert (diff == 0).sum() == 0 and abs(
        logrank(data(a), data(b)).pvalue - 0.000016
    ) < 0.0000005
    print(
        "yes, tie, agreement, comparison, p",
        sum(diff > 0),
        sum(diff == 0),
        sum(a),
        sum(b),
        logrank(data(a), data(b)).pvalue,
    )


ref = predict(design(Z, Z))
evaluate(ref)
assert sum(ref > 0) == 572 and sum(ref == 0) == 0
# Use the source cohort's native order. Match all original fields and outcomes as multisets.
from collections import Counter


def designrow(a):
    return [
        a["hormon"],
        int(a["size"] > 20) + int(a["size"] > 50),
        a["meno"],
        a["age"],
        a["nodes"],
        a["pgr"],
        a["er"],
    ]


G = [{k: int(v) for k, v in a.items()} for a in G]
z = np.array([designrow(a) for a in G], float)
days = np.array([a["rfstime"] for a in G])
events = np.array([a["status"] for a in G])
assert Counter(zip(map(tuple, z), days, events)) == Counter(
    zip(map(tuple, Z), np.rint(u * 30.4375), v)
)
orig = predict(design(z, Z))
assert Counter(zip(orig, days, events, z[:, 0])) == Counter(
    zip(ref, np.rint(u * 30.4375), v, Z[:, 0])
)
grade = z.copy()
grade[:, 1] = [a["grade"] - 1 for a in G]
directions = []
for name, values, scale in [
    ("size", z, Z),
    ("grade", grade, Z),
    ("train scale", z, X),
    ("both", grade, X),
]:
    diff = predict(design(values, scale))
    assert not (diff == 0).any()
    directions.append(diff > 0)
    a = (diff > 0) == z[:, 0]

    def obs(m):
        return CensoredData.right_censored(days[m], events[m] == 0)

    print(
        name,
        sum(diff > 0),
        sum(diff == 0),
        sum((diff > 0) & (orig < 0)),
        sum((diff < 0) & (orig > 0)),
        sum(a),
        logrank(obs(a), obs(~a)).pvalue,
    )
    print("score changes", sum(diff != orig), np.median(abs(diff - orig)))
split = np.zeros_like(orig)
for group in (0, 1):
    mask = z[:, 2] == group
    split[mask] = predict(design(z[mask], z[mask]))
assert not np.any(split == 0)
print(
    "continuous scaling by menopause, categorical vocabulary fixed",
    sum(split > 0),
    sum((split > 0) & (orig < 0)),
    sum((split < 0) & (orig > 0)),
)
print("boundary 20", sum(int(a["size"]) == 20 for a in G))
rng = np.random.default_rng(20270102)
switches = []
ties = []
full = []
for _ in range(100):
    complete = True
    batch = np.zeros_like(orig)
    for ix in rng.permutation(len(z)).reshape(7, 98):
        complete &= len(set(z[ix, 1])) == 3 and len(set(z[ix, 2])) == 2
        assert np.array_equal(predict(design(z[ix], X)) > 0, directions[2][ix])
        scaled = design(z[ix], z[ix])
        assert np.isfinite(scaled).all()
        batch[ix] = predict(scaled)
    full.append(complete)
    ties.append(
        (sum((batch == 0) & (z[:, 0] == 0)), sum((batch == 0) & (z[:, 0] == 1)))
    )
    switches.append(batch * orig < 0)
print(
    "full vocabulary",
    sum(full),
    np.percentile(np.sum(switches, axis=1)[full], [0, 50, 100]),
)
print(
    "zero score counts by recorded treatment",
    np.sum(ties, axis=0),
    "partitions with ties",
    np.any(ties, axis=1).sum(),
)
print(
    "random groups of 98, min median max",
    np.percentile(np.sum(switches, axis=1), [0, 50, 100]),
    "ever",
    np.any(switches, axis=0).sum(),
)
# Check direction stability under lower precision in the network.
for key in weights:
    weights[key] = weights[key].astype("f4")
for values, scale in [(z, Z), (grade, Z), (z, X), (grade, X)]:
    d = predict(design(values, scale).astype("f4"))
    assert np.array_equal(d > 0, directions.pop(0))
