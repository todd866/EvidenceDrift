"""Compare all pairs in the nine-image grid in PMC4185215, Fig. 5B."""

import hashlib
import io
import itertools
import json
import sys
from pathlib import Path
from urllib.request import urlopen

import numpy as np
from PIL import Image
from scipy.ndimage import gaussian_filter
from scipy.stats import fisher_exact

URL = (
    "https://cdn.ncbi.nlm.nih.gov/pmc/blobs/d17b/4185215/3f963673625d/nihms621410f5.jpg"
)
SHA = "0e6f5c2be8993cc43655c95a408cdb3e3b610ffcb290bf8ff71d402df1d349f2"


def compare(panels):
    """Compare corresponding pixels without alignment or intensity tuning."""
    features = {}
    for name, panel in panels.items():
        raw = np.asarray(panel, dtype=float)
        if raw.shape != (139, 278):
            raise ValueError("Unexpected panel dimensions")
        middle = raw[25:107, 10:268]
        # Filter only the interior. No signal from the treatment or ID text.
        detail = middle - gaussian_filter(middle, 4, mode="mirror")
        edges = np.diff(middle, axis=1)
        features[name] = [v.ravel() for v in (middle, detail, edges)]
    rows = []
    for a, b in itertools.combinations(features, 2):
        scores = {}
        for metric, x, y in zip(
            ("raw", "detail", "horizontal_difference"), features[a], features[b]
        ):
            if not np.std(x) or not np.std(y):
                raise ValueError("Constant feature")
            scores[metric] = round(float(np.corrcoef(x, y)[0, 1]), 6)
        rows.append(dict(pair=[a, b], **scores))
    return sorted(rows, key=lambda r: -r["detail"])


def audit(data):
    if hashlib.sha256(data).hexdigest() != SHA:
        raise ValueError("Image changed. Recheck grid geometry before comparing.")
    gray = np.asarray(Image.open(io.BytesIO(data)).convert("L"))
    panels = {
        f"{group}{i}": gray[y : y + 139, x : x + 278]
        for group, x in zip(("MET", "LD", "HD"), (5, 296, 587))
        for i, y in enumerate((491, 637, 783))
    }
    return compare(panels)


def sensitivity():
    # Hypothetical complete ascertainment among the animals in S10A, C and D.
    return {
        "two_sided_fisher_2_of_10_vs_0_of_9": float(
            fisher_exact([[2, 8], [0, 9]]).pvalue
        ),
        "one_sided_95_upper_0_of_9": 1 - 0.05 ** (1 / 9),
    }


if __name__ == "__main__":
    if len(sys.argv) > 1:
        data = Path(sys.argv[1]).read_bytes()
    else:
        with urlopen(URL, timeout=30) as response:
            data = response.read()
    print(
        json.dumps(
            {"comparisons": audit(data), "sensitivity": sensitivity()},
            allow_nan=False,
            indent=2,
        )
    )
