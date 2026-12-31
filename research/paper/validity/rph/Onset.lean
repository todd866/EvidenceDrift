namespace Onset

-- Counts of postoperative positives at four fixed scores in ascending order.
structure Bins where
  a : Nat
  b : Nat
  c : Nat
  d : Nat
deriving DecidableEq

def add (x y : Bins) : Bins :=
  ⟨x.a+y.a, x.b+y.b, x.c+y.c, x.d+y.d⟩

def total (x : Bins) : Nat := x.a+x.b+x.c+x.d

-- Split known-baseline events into those initially negative and positive.
structure World where
  newCases : Bins
  prior : Bins

def A : World := ⟨⟨30,80,130,160⟩,⟨85,248,313,405⟩⟩
def B : World := ⟨⟨100,180,75,45⟩,⟨15,148,368,520⟩⟩

-- Capacities and missing-baseline cells fixed in both worlds.
def within (x n : Bins) : Prop := x.a ≤ n.a ∧ x.b ≤ n.b ∧ x.c ≤ n.c ∧ x.d ≤ n.d
def valid (w : World) : Prop :=
  within w.newCases ⟨860,600,400,237⟩ ∧ within w.prior ⟨110,296,429,571⟩ ∧
  total w.newCases = 400 ∧ total w.prior = 1051

def observed (w : World) : Bins :=
  add (add w.newCases w.prior) ⟨0,273,337,406⟩

-- 1237 baseline negatives flagged. At threshold 1/4, benefit iff 3TP > FP.
def favourable (w : World) : Prop :=
  4*(w.newCases.b+w.newCases.c+w.newCases.d) > 1237

theorem witnesses : valid A ∧ valid B ∧ observed A = observed B ∧
    favourable A ∧ ¬ favourable B := by
  unfold valid within favourable
  decide

theorem cannotRecover :
    ¬ ∃ f : Bins → Prop, ∀ w : World, valid w → (f (observed w) ↔ favourable w) := by
  rintro ⟨f,h⟩
  obtain ⟨va,vb,same,yes,no⟩ := witnesses
  have ha := (h A va).mpr yes
  rw [same] at ha
  exact no ((h B vb).mp ha)

-- Italian data. x is the number with both delirium flags and poor mobility.
theorem feasible (x : Nat) :
    (∃ a b c : Nat, a ≤ 1048 ∧ b ≤ 34 ∧ c ≤ 182 ∧ x ≤ 228 ∧
      b+x = 143 ∧ c+x = 195 ∧ a+b+c+x = 532) ↔ (109 ≤ x ∧ x ≤ 143) := by
  constructor
  · rintro ⟨a,b,c,h⟩
    omega
  · intro h
    refine ⟨194+x,143-x,195-x,?_⟩
    omega

theorem sign (x : Nat) (h : x ≤ 143) :
    (195-x)*1048 > (194+x)*182 ↔ x ≤ 137 := by omega

end Onset
