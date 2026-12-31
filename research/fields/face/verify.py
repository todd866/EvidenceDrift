"""Reproduce the numerical record. Full source pass uses temporary public inputs."""

import hashlib
import os
import subprocess
import sys
import tempfile
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
os.chdir(HERE)
os.environ.update(OPENBLAS_NUM_THREADS="1", OMP_NUM_THREADS="1")


def replay(script, output, *args):
    actual = subprocess.check_output([sys.executable, script, *args], text=True)
    if actual != Path(output).read_text():
        raise ValueError(f"Check {script} against {output}")
    print("ok", output, flush=True)


def fetch(root, name, url, digest=None):
    raw = subprocess.check_output(
        ["curl", "-fsSL", "--max-time", "120", "--retry", "2", url]
    )
    if digest and hashlib.sha256(raw).hexdigest() != digest:
        raise ValueError(f"{name} differs from audited version")
    path = root / name
    path.write_bytes(raw)
    return path


def sources(root):
    base = "https://pmc-oa-opendata.s3.amazonaws.com/"
    supplement = fetch(root, "supplement.pdf", base + "PMC4874031.1/ncomms11616-s1.pdf")
    replay("genetics.py", "genetics.tsv", supplement)
    far = fetch(root, "far.xml", base + "PMC6561681.1/PMC6561681.1.xml")
    replay("../ecology/shore_loss.py", "../ecology/shore_loss.txt", far)
    cldf = "https://raw.githubusercontent.com/D-PLACE/dplace-dataset-sccs/6857ed61d7ed6cb91ac03622a5086b97e7df6ae5/cldf/"
    fetch(
        root,
        "societies.csv",
        cldf + "societies.csv",
        "73b02e45a3268243eb94357a59911f3d02e44ac244ec9f133162c52b65293a45",
    )
    fetch(
        root,
        "data.csv",
        cldf + "data.csv",
        "9044fd1a64843fd8df48d3089b76bc1297e710ebad7a7052be07e3f697c74b0d",
    )
    replay("social.py", "social.txt", root)
    archive = fetch(
        root, "ct.zip", "https://data.mendeley.com/public-api/zip/vb9ggffgdp/download/2"
    )
    with zipfile.ZipFile(archive) as z:
        mask = root / "all.npy"
        mask.write_bytes(z.read("Mandibles segmented from CT/all.npy"))
    replay("voxel.py", "voxel.txt", mask)


if __name__ == "__main__":
    subprocess.run(["lean", "+leanprover/lean4:v4.36.0", "Histories.lean"], check=True)
    subprocess.run([sys.executable, "test_jaw.py"], check=True)
    replay("trauma.py", "trauma.txt")
    replay("mixtures.py", "mixtures.txt")
    replay("../ecology/hidden.py", "../ecology/hidden.txt")
    replay("experiment.py", "results.txt")
    if "--sources" in sys.argv:
        with tempfile.TemporaryDirectory() as d:
            sources(Path(d))
