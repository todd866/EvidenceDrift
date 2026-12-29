-- Synthetic binary exposure tables. Natural-number arithmetic throughout.
namespace Interaction

-- a,b are events and non-events with metformin, c,d without.
structure Stratum where
  a : Nat
  b : Nat
  c : Nat
  d : Nat

def n (s : Stratum) := s.a + s.b + s.c + s.d
def num (s : Stratum) := s.a * s.d
def den (s : Stratum) := s.b * s.c
def plus (s t : Stratum) : Stratum :=
  ⟨s.a+t.a, s.b+t.b, s.c+t.c, s.d+t.d⟩

-- x is the number of cases on statin alone. All eight cells are
-- positive for 1 ≤ x ≤ 19. The first stratum is on statin.
def onS (x : Nat) : Stratum := ⟨21-x, 30+x, x, 25-x⟩
def offS (x : Nat) : Stratum := ⟨5+x, 20-x, 38-x, 13+x⟩
def margins (s t : Stratum) : List Nat :=
  let u := plus s t
  [u.a,u.b,u.c,u.d, s.a+s.b,s.c+s.d,t.a+t.b,t.c+t.d,
   s.a+s.c,s.b+s.d,t.a+t.c,t.b+t.d]

-- Cross multiplication avoids truncation. The MH sums use 1/n weights.
def summary (s t : Stratum) : Prop :=
  0 < den s ∧ 0 < den t ∧ 0 < den (plus s t) ∧
  25 * num (plus s t) = 13 * den (plus s t) ∧
  4 * (num s * n t + num t * n s) = 3 * (den s * n t + den t * n s)
instance (s t : Stratum) : Decidable (summary s t) := by
  unfold summary
  infer_instance

def lowerOnStatin (x : Nat) : Prop :=
  num (onS x) * den (offS x) < num (offS x) * den (onS x)

theorem sameReports :
    margins (onS 4) (offS 4) = margins (onS 10) (offS 10) ∧
    summary (onS 4) (offS 4) ∧ summary (onS 10) (offS 10) := by decide

theorem opposite :
    num (onS 4) > den (onS 4) ∧ num (offS 4) < den (offS 4) ∧
    num (onS 10) < den (onS 10) ∧ num (offS 10) > den (offS 10) := by decide

theorem noDecoder (f : List Nat → Prop)
    (correct : ∀ x, summary (onS x) (offS x) →
      (f (margins (onS x) (offS x)) ↔ lowerOnStatin x)) : False := by
  have h := (correct 10 sameReports.2.2).mpr (by unfold lowerOnStatin; decide)
  rw [← sameReports.1] at h
  have hn : ¬ lowerOnStatin 4 := by unfold lowerOnStatin; decide
  exact hn ((correct 4 sameReports.2.1).mp h)

#print axioms sameReports
#print axioms opposite
#print axioms noDecoder
end Interaction
