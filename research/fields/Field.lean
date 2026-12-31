/- The shared form. A field is its results, one line each, and the question they are used to answer. -/
namespace Science

inductive Measure | rr | or | other deriving DecidableEq, Repr
inductive Says | lower | higher | noDifference deriving DecidableEq, Repr

/-- People with the outcome, and people followed: first the arm being tried, then the arm it is compared with. -/
structure Counts where
  a : Nat
  n : Nat
  c : Nat
  m : Nat
  deriving DecidableEq, Repr

/-- One published comparison, as printed. `scale` is 100 for a ratio printed to two places. -/
structure Result where
  source : Nat
  counts : Option Counts
  measure : Measure
  scale : Nat
  ratio : Nat
  low : Nat
  high : Nat
  says : Says
  deriving DecidableEq, Repr

/-- `top / bottom` rounds to `printed / scale`. -/
def rounds (top bottom scale printed : Nat) : Bool :=
  let x := top * scale
  let y := printed * bottom
  0 < bottom && 2 * ((x - y) + (y - x)) ≤ bottom

/-- The printed counts are possible and give the printed ratio. -/
def Result.countsAgree (r : Result) : Bool :=
  match r.counts with
  | none => true
  | some k => k.a ≤ k.n && k.c ≤ k.m && match r.measure with
    | .rr => rounds (k.a * k.m) (k.c * k.n) r.scale r.ratio
    | .or => rounds (k.a * (k.m - k.c)) (k.c * (k.n - k.a)) r.scale r.ratio
    | .other => true

/-- The conclusion is the one the interval supports. -/
def Result.conclusionAgrees (r : Result) : Bool :=
  r.low ≤ r.ratio && r.ratio ≤ r.high && match r.says with
    | .lower => r.high < r.scale
    | .higher => r.scale < r.low
    | .noDifference => r.low ≤ r.scale && r.scale ≤ r.high

def Result.holds (r : Result) : Bool := r.countsAgree && r.conclusionAgrees

/-- What could really be going on, what the studies record of it, and the question a doctor or patient is asking. -/
structure Field (Real Record Answer : Type) where
  possible : Real → Prop
  record : Real → Record
  question : Real → Answer

variable {Real Record Answer : Type}

/-- What was found answers the question: every reality it fits gives the same answer.
Chance is a separate matter, which the intervals carry. -/
def Field.answers (F : Field Real Record Answer) (found : Record) : Prop :=
  ∀ x y, F.possible x → F.possible y → F.record x = found → F.record y = found → F.question x = F.question y

/-- What was found fits two realities in which the question has different answers. More patients in the same studies would not help. -/
def Field.cannotAnswer (F : Field Real Record Answer) (found : Record) : Prop :=
  ∃ x y, F.possible x ∧ F.possible y ∧ F.record x = found ∧ F.record y = found ∧ F.question x ≠ F.question y

theorem Field.cannotAnswer_iff (F : Field Real Record Answer) (found : Record) :
    F.cannotAnswer found ↔ ¬ F.answers found := by
  constructor
  · rintro ⟨x, y, px, py, rx, ry, ne⟩ h
    exact ne (h x y px py rx ry)
  · intro h
    apply Classical.byContradiction
    intro no
    exact h fun x y px py rx ry => Classical.byContradiction fun ne => no ⟨x, y, px, py, rx, ry, ne⟩

/-- Every paper can be right while the field cannot answer: each true statement about what was
recorded stays true in both realities, and the two realities answer the question differently. -/
theorem Field.papers_right_field_silent (F : Field Real Record Answer) (found : Record) (h : F.cannotAnswer found) :
    ∃ x y, F.question x ≠ F.question y ∧
      ∀ paper : Record → Prop, paper found → paper (F.record x) ∧ paper (F.record y) := by
  obtain ⟨x, y, _, _, rx, ry, ne⟩ := h
  exact ⟨x, y, ne, fun paper hp => ⟨rx ▸ hp, ry ▸ hp⟩⟩

end Science

namespace Science

/-- A registry row can count multiple events for one affected participant. -/
structure Episodes where
  source : Nat
  people : Counts
  left : Nat
  right : Nat
  deriving DecidableEq, Repr

def Episodes.valid (affected atRisk events : Nat) : Bool :=
  0 < atRisk && affected ≤ atRisk && affected ≤ events && (affected != 0 || events == 0)

def Episodes.holds (r : Episodes) : Bool :=
  valid r.people.a r.people.n r.left && valid r.people.c r.people.m r.right

def Episodes.reversed (r : Episodes) : Bool :=
  let x := r.people.a * r.people.m
  let y := r.people.c * r.people.n
  let u := r.left * r.people.m
  let v := r.right * r.people.n
  (x < y && u > v) || (x > y && u < v)

end Science

namespace Science

structure ExactTable where
  source : Nat
  cells : Counts
  scale : Nat
  printed : Nat
  deriving DecidableEq, Repr

def combinations (n : Nat) : Nat → Nat
  | 0 => 1
  | k+1 => combinations n k * (n-k) / (k+1)

-- Conditional on the margins. Infeasible allocations have zero weight.
def ExactTable.weights (t : ExactTable) : List Nat :=
  let r := t.cells
  let k := r.a + r.c
  (List.range (k+1)).map fun i => combinations r.n i * combinations r.m (k-i)

def ExactTable.tail (t : ExactTable) : Nat :=
  let r := t.cells
  let observed := combinations r.n r.a * combinations r.m r.c
  (t.weights.filter (· ≤ observed)).sum

def ExactTable.holds (t : ExactTable) : Bool :=
  let r := t.cells
  0 < r.n && 0 < r.m && r.a ≤ r.n && r.c ≤ r.m && 0 < t.scale &&
    t.weights.sum == combinations (r.n+r.m) (r.a+r.c) &&
    rounds t.tail t.weights.sum t.scale t.printed

end Science

namespace Science
-- First sign is the regulator classification, second the published portrayal.
-- Missing means no publication under the source study's criteria.
structure Flow where
  source : Nat
  pp : Nat
  pn : Nat
  missingP : Nat
  np : Nat
  nn : Nat
  missingN : Nat
  size : Nat
  transparentPct : Nat
  deriving DecidableEq, Repr

def Flow.holds (f : Flow) : Bool :=
  f.pp + f.pn + f.missingP + f.np + f.nn + f.missingN == f.size &&
  rounds (f.pp + f.nn) f.size 100 f.transparentPct

def Flow.visible (f : Flow) := (f.pp + f.np, f.pn + f.nn)
def Flow.regulatorPositive (f : Flow) := f.pp + f.pn + f.missingP
end Science

namespace Science
/-- A published percentage checked against a tally from a table or supplement.
    Scale denotes units per percent, so 56.5% has scale 10 and printed 565. -/
structure Frequency where
  source : Nat
  cases : Nat
  total : Nat
  scale : Nat
  printed : Nat
  deriving DecidableEq, Repr

def Frequency.holds (f : Frequency) : Bool :=
  f.cases ≤ f.total && f.scale > 0 && f.printed ≤ 100 * f.scale &&
    rounds f.cases f.total (100 * f.scale) f.printed

end Science
