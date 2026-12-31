import Std
namespace Costs
-- QALY gain q in millionths. Cost c and NMB in milli-euros.
def benefit (w q c : Int) := w * q - c  -- w in thousands of euros

-- Include both rounding boundaries. No sign ambiguity from hidden digits.
theorem pooledHealth (q c : Int) (hq : q ≤ 3950) (hc : 210825 ≤ c) :
    benefit 50 q c ≤ -13325 := by unfold benefit; omega
theorem pooledCombined (q c : Int) (hq : q ≤ 3950) (hc : 209595 ≤ c) :
    benefit 50 q c ≤ -12095 := by unfold benefit; omega
theorem employedCombined (q c : Int) (hq : q ≤ 5950) (hc : 238315 ≤ c) :
    benefit 34 q c ≤ -36015 := by unfold benefit; omega

-- Raising the threshold cancels costs for any common inputs.
theorem shift (q c : Int) : benefit 50 q c - benefit 34 q c = 16*q := by
  unfold benefit
  omega

-- The common change in benefit can even be real-valued. Closed integer
-- intervals in euros bound it after both NMBs are rounded to whole euros.
theorem distinctShifts (lo hi : Int)
    (h : 77 ≤ lo ∧ lo ≤ 79) (s : 64 ≤ hi ∧ hi ≤ 66) : hi < lo := by omega

-- The mean identity does not require independence of costs and outcomes.
theorem sumIdentity (w : Int) (draws : List (Int × Int)) :
    (draws.map fun x => benefit w x.1 x.2).sum =
    benefit w (draws.map Prod.fst).sum (draws.map Prod.snd).sum := by
  induction draws with
  | nil => simp [benefit]
  | cons x xs ih =>
    simp only [List.map_cons, List.sum_cons, ih]
    simp only [benefit, Int.mul_add]
    omega

-- A nonnegative common effect cannot give a decreasing UK societal NMB.
theorem uk (q c : Int) (h : 0 ≤ q) (lo : 387500 ≤ benefit 34 q c) :
    50500 < benefit 50 q c := by unfold benefit at *; omega
end Costs
