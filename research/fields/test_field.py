"""python3 fields/test_field.py: the format must refuse what it should refuse."""
import json, os, shutil, sys, tempfile
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import field

GOOD = dict(id="a1", source="1", where="Table 2", who="adults", tried="drug", against="placebo", counted="deaths", a="10", n="100", c="20", m="100",
            measure="RR", ratio="0.50", low="0.25", high="1.01", says="no difference", would_refute="an interval that leaves out 1", conflict="", read_by="gpt,claude", sent="", note="")
REAL = "import Results\nopen Science\ndef F : Field Bool Unit Bool := ⟨fun _ => True, fun _ => (), id⟩\n"
APART = REAL + "theorem verdict : F.cannotAnswer () := ⟨true, false, trivial, trivial, rfl, rfl, by decide⟩\n"


def made(rows, real=None, **J):
    d = tempfile.mkdtemp()
    with open(d + "/results.tsv", "w") as f:
        f.write("\n".join("\t".join(x) for x in [field.COLUMNS] + [[r[c] for c in field.COLUMNS] for r in rows]) + "\n")
    json.dump(dict(dict(question="Does it work?", verdict=None, found="", checked_by="", wrong_if="", not_yet=[]), **J), open(d + "/field.json", "w"))
    if real: open(d + "/Real.lean", "w").write(real)
    return d


def refused(d):
    try:
        field.check(d)
    except ValueError as e:
        return str(e)
    raise AssertionError("it was accepted")


def test_lean_finds_the_rows_that_do_not_hold():
    d = made([GOOD, dict(GOOD, id="a2", ratio="0.60"), dict(GOOD, id="a3", says="lower"), dict(GOOD, id="a4", a="101"),
              dict(GOOD, id="a5", measure="OR", ratio="0.44"), dict(GOOD, id="a6", a="", n="", c="", m="")])
    h = field.check(d)
    assert h == dict(a1=True, a2=False, a3=False, a4=False, a5=True, a6=True)
    assert "a2, a3, a4" in field.step(d, h) and "a2_fails" in open(d + "/Results.lean").read()


def test_a_row_must_say_what_was_done_and_what_would_refute_it():
    assert "tried is empty" in refused(made([dict(GOOD, tried="")]))
    assert "would_refute is empty" in refused(made([dict(GOOD, would_refute="")]))
    assert "share an id" in refused(made([GOOD, GOOD]))


def test_a_verdict_must_be_proved_and_match():
    assert field.check(made([GOOD], APART, verdict="cannot answer"))
    assert "does not" in refused(made([GOOD], APART, verdict="answers"))
    assert "unproved" in refused(made([GOOD], REAL + "theorem verdict : F.answers () := by sorry\n", verdict="answers"))
    assert "unproved" in refused(made([GOOD], REAL + "axiom h : F.answers ()\ntheorem verdict : F.answers () := h\n", verdict="answers"))
    refused(made([GOOD], REAL + "theorem verdict : F.answers () := by intro x y _ _ _ _; decide\n", verdict="answers"))


def test_the_next_step_is_in_order():
    s = lambda d: field.step(d, field.check(d))
    assert "first results" in s(made([]))
    assert "second system read" in s(made([dict(GOOD, read_by="gpt")]))
    assert "ask the question" in s(made([GOOD]))
    assert "try to break" in s(made([GOOD], APART, verdict="cannot answer", checked_by="gpt"))
    assert "source again for a1" in s(made([dict(GOOD, conflict="Table 1 prints 12 deaths")]))
    assert "source again" not in s(made([dict(GOOD, conflict="Table 1 prints 12 deaths", sent="PMC1")]))
    assert "question again: x" in s(made([GOOD], APART, verdict="cannot answer", checked_by="gpt, claude", not_yet=["x"]))
    assert s(made([GOOD], APART, verdict="cannot answer", checked_by="gpt, claude")) == ""


def test_frequency_precision_and_denominators():
    d = made([])
    row = dict(GOOD, cases="5", total="8", percent="62.5")
    rows = [row, dict(row, id="a2", percent="60.0"), dict(row, id="a3", cases="0", total="0"),
            dict(row, id="a4", cases="9", percent="112.5"), dict(row, id="a5", cases="11", total="18", percent="61"),
            dict(row, id="a6", cases="11", total="18", percent="61.0")]
    with open(d + "/results.tsv", "w") as f:
        f.write("\n".join("\t".join(x) for x in [field.FREQUENCY_COLUMNS] +
                          [[r[c] for c in field.FREQUENCY_COLUMNS] for r in rows]) + "\n")
    assert field.check(d) == dict(a1=True, a2=False, a3=False, a4=False, a5=True, a6=False)
    for value in ("62%", "-1", "6e1", "1.2.3"):
        try:
            field.literal(dict(row, percent=value))
        except ValueError:
            continue
        raise AssertionError(value)


def test_the_fields_kept_here_are_up_to_date():
    for n in field.names():
        d = os.path.join(field.HERE, n); before = open(d + "/Results.lean").read()
        field.check(d)
        assert open(d + "/Results.lean").read() == before, n + ": run field.py check"


if __name__ == "__main__":
    from concurrent.futures import ThreadPoolExecutor
    T = [f for k, f in list(globals().items()) if k.startswith("test_")]
    with ThreadPoolExecutor(3) as p:
        for f, r in [(f, p.submit(f)) for f in T]: r.result(); print("ok", f.__name__)
