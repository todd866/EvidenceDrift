/- LeanScience LSC1. One checked representation for many citation records. -/
namespace LeanScience

structure Citation where
  sourceId : Nat
  citingId : Nat
  flags : Fin 64
  deriving DecidableEq, Repr

def pack (delta : Nat) (flags : Fin 64) : Nat := delta * 64 + flags.val

def unpack (sourceId previous word : Nat) : Citation :=
  ⟨sourceId, previous + word / 64, ⟨word % 64, Nat.mod_lt _ (by decide)⟩⟩

theorem recover (sourceId previous target : Nat) (flags : Fin 64)
    (ordered : previous < target) :
    unpack sourceId previous (pack (target - previous) flags) =
      ⟨sourceId, target, flags⟩ := by
  have h := flags.isLt
  unfold unpack pack
  congr 1
  · omega
  · apply Fin.ext
    simp

-- Each bit is an observation. An XML location is required for the three
-- location-specific flags. XML-only extensions require a retraction link.
def legal (f : Nat) : Bool :=
  f < 64 && (f &&& 28 == 0 || f &&& 2 != 0) &&
    (f &&& 32 == 0 || (f &&& 16 != 0 && f &&& 1 == 0))

theorem tableHasAnchor (m : Fin 64) :
    legal m.val = true → m.val &&& 4 ≠ 0 → m.val &&& 2 ≠ 0 := by
  revert m
  decide

-- The citation can stay fixed while the role of the cited result changes.
structure Reading where
  link : Citation
  disputedResultPooled : Bool

theorem needsOutcomeEvidence :
    ¬ ∃ f : Citation → Bool, ∀ r : Reading, f r.link = r.disputedResultPooled := by
  rintro ⟨f,h⟩
  let c : Citation := ⟨1,2,7⟩
  have a : f c = true := h ⟨c,true⟩
  have b : f c = false := h ⟨c,false⟩
  simp [a] at b

def readNat (data : ByteArray) (start : Nat) : Except String (Nat × Nat) := do
  let mut n := 0
  for i in [:6] do
    let pos := start + i
    if h : pos < data.size then
      let b := data[pos].toNat
      if i > 0 && b == 0 then throw "noncanonical integer"
      n := n + (b % 128) * 128^i
      if b < 128 then return (n, pos + 1)
    else throw "truncated integer"
  throw "oversized integer"

structure Batch where
  sources : Array Nat
  links : Array Citation

def decode (data : ByteArray) : Except String Batch := do
  if data.extract 0 4 != "LSC1".toUTF8 then throw "format"
  let (count,start) ← readNat data 4
  let mut pos := start
  let mut last := 0
  let mut sources := #[]
  let mut links := #[]
  for _ in [:count] do
    let (s,k) ← readNat data pos
    if s ≤ last || s > 4294967295 then throw "source order"
    last := s
    sources := sources.push s
    let (degree,j) ← readNat data k
    pos := j
    let mut prev := 0
    for _ in [:degree] do
      let (word,stop) ← readNat data pos
      pos := stop
      let e := unpack s prev word
      if e.citingId ≤ prev || e.citingId > 4294967295 || e.citingId == s ||
          !(legal e.flags.val) then throw "invalid edge"
      links := links.push e
      prev := e.citingId
  if pos != data.size then throw "trailing bytes"
  return ⟨sources,links⟩

end LeanScience

def main (args : List String) : IO Unit := do
  let file :: opts := args | throw (IO.userError "expected .lsc file")
  let start ← IO.monoMsNow
  let bytes ← IO.FS.readBinFile file
  match LeanScience.decode bytes with
  | .error msg => throw (IO.userError msg)
  | .ok batch =>
    let stop ← IO.monoMsNow
    IO.eprintln s!"{batch.sources.size} sources, {batch.links.size} links, read and decoded in {stop - start} ms"
    if opts == ["--dump"] then
      for s in batch.sources do IO.println s!"{s}"
      for e in batch.links do IO.println s!"{e.sourceId} {e.citingId} {e.flags.val}"
