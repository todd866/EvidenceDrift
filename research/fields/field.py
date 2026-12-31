"""Fields: each field's published results in one compact Lean file, and whether they answer the question they are used for.

  python3 fields/field.py status            every field and its next step
  python3 fields/field.py check [NAME]      rebuild Results.lean from results.tsv and have Lean check it, with Real.lean if there is one
  python3 fields/field.py new NAME          start a field

results.tsv has one line per published comparison, copied as printed. Lean decides which lines hold. A line that fails is a lead about
that paper, or a slip in copying it, and says nothing yet about which. `conflict` is for what Lean cannot see: another place that prints
something different for the same thing."""
import csv, json, os, re, subprocess, sys, tempfile

HERE = os.path.dirname(os.path.abspath(__file__))
TOOLCHAIN = "+leanprover/lean4:v4.36.0"
COLUMNS = ("id source where who tried against counted a n c m measure ratio low high says would_refute conflict read_by sent note").split()
EPISODE_COLUMNS = "id source where who tried against counted a n c m events_a events_c would_refute conflict read_by sent note".split()
FLOW_COLUMNS = "id source where who tried against counted pp pn missingP np nn missingN size transparentPct would_refute conflict read_by sent note".split()
FREQUENCY_COLUMNS = "id source where who tried against counted cases total percent would_refute conflict read_by sent note".split()
EXACT_COLUMNS = "id source where who tried against counted a n c m fisher_two would_refute conflict read_by sent note".split()
SAYS = {"lower": ".lower", "higher": ".higher", "no difference": ".noDifference"}
MEASURES = {"RR": ".rr", "OR": ".or", "other": ".other"}
VERDICTS = {"answers": ".answers", "cannot answer": ".cannotAnswer"}  # what field.json may say, and what the theorem must then state
AXIOMS = {"propext", "Classical.choice", "Quot.sound"}  # Lean's own


def names(root=HERE):
    return sorted(d for d in os.listdir(root) if os.path.isfile(os.path.join(root, d, "field.json")))


def rows(folder):
    with open(os.path.join(folder, "results.tsv"), newline="") as f:
        r = csv.DictReader(f, delimiter="\t")
        if r.fieldnames not in (COLUMNS, EPISODE_COLUMNS, EXACT_COLUMNS, FLOW_COLUMNS, FREQUENCY_COLUMNS):
            raise ValueError("results.tsv columns must be: " + " ".join(COLUMNS))
        return list(r)


def readers(who):
    return {x.strip() for x in who.split(",") if x.strip()}


def literal(row):
    """One Lean line for one row, or a reason why it cannot be written."""
    i = row["id"]
    if not re.fullmatch(r"[a-z][A-Za-z0-9_]*", i):
        raise ValueError(f"{i!r}: id must be a short name such as heijnen")
    for k in ("where", "who", "tried", "against", "counted", "would_refute"):
        if not row[k].strip():
            raise ValueError(f"{i}: {k} is empty")
    if "percent" in row:
        nums = [row[k] for k in ("source", "cases", "total")]
        p = row["percent"]
        if not all(re.fullmatch("[0-9]+", x) for x in nums) or not re.fullmatch(r"[0-9]+(?:[.][0-9]+)?", p):
            raise ValueError(f"{i}: expected PMID, numerator, denominator and percentage")
        scale = 10 ** len(p.partition(".")[2])
        return f"def {i} : Frequency := ⟨{', '.join(nums)}, {scale}, {int(p.replace('.', ''))}⟩"
    if "transparentPct" in row:
        nums = [row[k] for k in ["source", *FLOW_COLUMNS[7:15]]]
        if not all(re.fullmatch(r"[0-9]+", x) for x in nums):
            raise ValueError(f"{i}: expected PMID, six counts, total and percentage")
        return f"def {i} : Flow := ⟨{', '.join(nums)}⟩"
    if "fisher_two" in row:
        nums = [row[k] for k in "ancm"]
        p = row["fisher_two"]
        if not all(re.fullmatch("[0-9]+", x) for x in [row["source"], *nums]) or not re.fullmatch(r"0[.][0-9]+|1[.]0+", p):
            raise ValueError(f"{i}: expected PMID, counts and decimal two-sided Fisher p")
        return f"def {i} : ExactTable := ⟨{row['source']}, ⟨{', '.join(nums)}⟩, {10**(len(p)-2)}, {int(p.replace('.', ''))}⟩"
    if "events_a" in row:
        nums = [row[k] for k in ("a","n","c","m","events_a","events_c")]
        if not re.fullmatch(r"NCT[0-9]{8}", row["source"]) or not all(re.fullmatch("[0-9]+", n) for n in nums):
            raise ValueError(f"{i}: invalid registry ID or count")
        a,n,c,m,x,y = nums
        return f"def {i} : Episodes := ⟨{int(row['source'][3:])}, ⟨{a}, {n}, {c}, {m}⟩, {x}, {y}⟩"
    if not row["source"].isdigit() or row["says"] not in SAYS or row["measure"] not in MEASURES:
        raise ValueError(f"{i}: source must be a PMID, says one of {list(SAYS)}, measure one of {list(MEASURES)}")
    nums = [row[k] for k in ("ratio", "low", "high")]
    if not all(re.fullmatch(r"\d+(\.\d+)?", x) for x in nums):
        raise ValueError(f"{i}: ratio, low and high must be numbers as printed")
    d = max(len(x.partition(".")[2]) for x in nums)
    whole = [int(x.partition(".")[0] + x.partition(".")[2].ljust(d, "0")) for x in nums]
    k = [row[x] for x in "ancm"]
    if any(k) and not all(x.isdigit() for x in k):
        raise ValueError(f"{i}: give all four counts or none")
    counts = f"some ⟨{', '.join(k)}⟩" if any(k) else "none"
    says = f"{row['tried']} against {row['against']}; {row['who']}; {row['counted']}; {row['where']}"
    return (f"/-- {says.replace('-/', '- /')} -/\ndef {i} : Result := ⟨{int(row['source'])}, {counts}, {MEASURES[row['measure']]}, "
            f"{10 ** d}, {whole[0]}, {whole[1]}, {whole[2]}, {SAYS[row['says']]}⟩")


def lean(cwd, out, *args):
    exe = os.path.expanduser("~/.elan/bin/lean")
    r = subprocess.run([exe if os.path.exists(exe) else "lean", TOOLCHAIN, *args], cwd=cwd, capture_output=True, text=True, timeout=120,
                       env={**os.environ, "LEAN_PATH": out})
    if r.returncode:
        raise ValueError((r.stdout + r.stderr).strip()[:1500])
    return r.stdout


def check(folder, write=True):
    """Which rows hold, according to Lean. Also compiles Real.lean, which must state `verdict`."""
    R = rows(folder)
    if len({r["id"] for r in R}) != len(R):
        raise ValueError("two rows share an id")
    kind = "Episodes" if R and "events_a" in R[0] else "Result"
    if R and "percent" in R[0]:
        kind = "Frequency"
    if R and "fisher_two" in R[0]:
        kind = "ExactTable"
    if R and "transparentPct" in R[0]:
        kind = "Flow"
    head = "import Field\n/- Written by fields/field.py from results.tsv. Do not edit. -/\nopen Science\n\n" + "\n".join(map(literal, R))
    head += f"\n\ndef results : List {kind} := [" + ", ".join(r["id"] for r in R) + "]\n"
    with tempfile.TemporaryDirectory() as t:
        lean(HERE, t, "-o", f"{t}/Field.olean", "Field.lean")
        open(f"{t}/Ask.lean", "w").write(head + f"#eval results.map {kind}.holds\n")
        said = re.findall(r"\b(true|false)\b", lean(t, t, "Ask.lean")) if R else []
        assert len(said) == len(R)
        holds = {r["id"]: s == "true" for r, s in zip(R, said)}
        good, bad = [i for i in holds if holds[i]], [i for i in holds if not holds[i]]
        text = head + f"\ntheorem hold : [{', '.join(good)}].all {kind}.holds = true := by decide +kernel\n"
        text += "".join(f"theorem {i}_fails : {i}.holds = false := by decide +kernel\n" for i in bad)
        open(f"{t}/Results.lean", "w").write(text)
        lean(t, t, "-o", f"{t}/Results.olean", "Results.lean")
        if write:
            open(os.path.join(folder, "Results.lean"), "w").write(text)
        real = os.path.join(folder, "Real.lean")
        if os.path.exists(real):
            open(f"{t}/Real.lean", "w").write(open(real).read() + "\n#check @verdict\n#print axioms verdict\n")
            says = lean(t, t, "Real.lean")
            used = {a.strip() for x in re.findall(r"depends on axioms: \[([^\]]*)\]", says) for a in x.split(",")}
            if used - AXIOMS:
                raise ValueError(f"the verdict rests on something unproved: {', '.join(sorted(used - AXIOMS))}")
            v = json.load(open(os.path.join(folder, "field.json")))["verdict"]
            if v and VERDICTS.get(v, "?") not in says:
                raise ValueError(f"field.json says {v!r} and the theorem named verdict does not")
    return holds


def step(folder, holds):
    """The one next thing to do for this field."""
    J, R = json.load(open(os.path.join(folder, "field.json"))), rows(folder)
    if not R:
        return "put its first results in results.tsv, as printed"
    bad = [r["id"] for r in R if (not holds[r["id"]] or r["conflict"].strip()) and not r["sent"].strip()]
    if bad:
        return "read the source again for " + ", ".join(bad) + "; if copied correctly, send the paper to the blind check (hunt/FINDERS.md) and fill in `sent`"
    unread = [r["id"] for r in R if len(readers(r["read_by"])) < 2]
    if unread:
        return "have a second system read the source for " + ", ".join(unread[:8]) + " without seeing these numbers, then compare"
    if J["verdict"] not in VERDICTS or not os.path.exists(os.path.join(folder, "Real.lean")):
        return "ask the question: write Real.lean and set the verdict (hunt/START.md, step 3)"
    if len(readers(J["checked_by"])) < 2:
        return "have a second system try to break the verdict: would a doctor believe both realities?"
    if J["not_yet"]:
        return "add the next results, then ask the question again: " + J["not_yet"][0]
    return ""


def report(root=HERE):
    """Lines for the start page, and the next step across all fields."""
    out, todo = [], ""
    for n in names(root):
        f = os.path.join(root, n)
        J = json.load(open(os.path.join(f, "field.json")))
        try:
            h = check(f, write=False)
            s = step(f, h)
            odd = sum(bool(r["conflict"].strip()) for r in rows(f))
            said = (J["verdict"] or "not asked yet").upper() + (" SO FAR" if J["verdict"] and J["not_yet"] else "")
            out.append(f"  {n}: {len(h)} results, {sum(not v for v in h.values())} do not hold, {odd} conflict with another source")
            out.append(f"    {J['question']} {said}")
            if J["found"]:
                out.append(f"    {J['found']}")
        except (ValueError, KeyError, OSError, subprocess.SubprocessError) as e:
            s = f"repair it, Lean or the table refuses it: {str(e)[:300]}"
            out.append(f"  {n}: BROKEN")
        todo = todo or (f"{n}: {s}" if s else "")
    return out, todo or "start a field (python3 fields/field.py new NAME). fields/README.md lists what is waiting"


def main(a):
    if a[:1] == ["status"]:
        out, todo = report()
        print("\n".join(out) + f"\nNEXT  {todo}")
    elif a[:1] == ["check"]:
        for n in a[1:] or names():
            h = check(os.path.join(HERE, n))
            print(f"{n}: {len(h)} results; do not hold: {', '.join(i for i in h if not h[i]) or 'none'}. Next: {step(os.path.join(HERE, n), h) or 'nothing'}")
    elif a[:1] == ["new"] and len(a) == 2 and re.fullmatch(r"[a-z][a-z0-9-]*", a[1]):
        f = os.path.join(HERE, a[1])
        os.makedirs(f)
        open(os.path.join(f, "results.tsv"), "w").write("\t".join(COLUMNS) + "\n")
        json.dump(dict(question="", verdict=None, found="", checked_by="", wrong_if="", not_yet=[]), open(os.path.join(f, "field.json"), "w"), indent=1)
        print(f"{f}: write the question a doctor or patient is asking in field.json, then fill results.tsv")
    else:
        sys.exit(__doc__)


if __name__ == "__main__":
    try:
        main(sys.argv[1:])
    except ValueError as e:
        sys.exit(f"field.py: {e}")
