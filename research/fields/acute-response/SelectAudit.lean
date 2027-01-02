import Std
namespace SelectAudit

-- Positive on both, urine only, MRI only and neither among GG2+ cases.
theorem forced (both urineOnly mriOnly neither : Nat)
    (total : both + urineOnly + mriOnly + neither = 62)
    (urine : both + urineOnly = 54) (mri : both + mriOnly = 38)
    (joint : both = 34) :
    neither = 4 ∧ both + urineOnly + mriOnly = 58 := by omega

-- Net benefit scaled by N*(q-p), with decision threshold p/q.
def score (detected biopsied p q : Int) := detected*q - biopsied*p

def best (t p q : Int) : Prop :=
  score t 168 p q > 0 ∧
  score t 168 p q > score 62 310 p q ∧
  score t 168 p q > score 54 144 p q ∧
  score t 168 p q > score 52 132 p q ∧
  score t 168 p q > score 38 78 p q ∧
  score t 168 p q > score 46 90 p q ∧
  score t 168 p q > score 34 54 p q ∧
  score t 168 p q > score 60 186 p q

theorem interval (p q : Int) (_h : 0 ≤ p) (_h' : p < q) :
    best 58 p q ↔ q < 9*p ∧ 13*p < 2*q := by
  unfold best score
  omega

theorem neverEvenTies (p q : Int) (_h : 0 ≤ p) (_h' : p < q) :
    score 56 168 p q < score 60 186 p q ∨
    score 56 168 p q < score 46 90 p q := by
  unfold score
  omega
#print axioms forced
#print axioms interval
#print axioms neverEvenTies
end SelectAudit
