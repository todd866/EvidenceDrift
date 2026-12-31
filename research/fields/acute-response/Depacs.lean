import Std

namespace Depacs
inductive Arm where
  | drug | placebo | outside
  deriving DecidableEq
inductive Endpoint where
  | composite | death
  deriving DecidableEq
open Arm Endpoint

-- Randomized allocation is a property of a pair.
def randomized (a b : Arm) : Bool :=
  (a == drug && b == placebo) || (a == placebo && b == drug)

-- Nominally significant lower incidence in the direction shown.
-- JAMA 2018 for the randomized contrasts, DEPACS Table 3 for outside comparisons.
def lower : Arm → Arm → Endpoint → Bool
  | drug, placebo, composite => true
  | drug, outside, _ => true
  | placebo, outside, _ => true
  | _, _, _ => false

theorem both_arms_lower : lower drug outside death && lower placebo outside death := by
  decide

theorem verdict (b : Arm) (e : Endpoint) :
    (randomized drug b && lower drug b e) = true ↔
      b = placebo ∧ e = composite := by
  cases b <;> cases e <;> decide

-- With only the two significant mortality comparisons to the outside group,
-- either ordering of the trial arms is logically possible (illustrative rates).
theorem outside_order_insufficient :
    ∃ d p m : Nat, d < m ∧ p < m ∧ d < p ∧
      ∃ d' p' : Nat, d' < m ∧ p' < m ∧ p' < d' := by
  exact ⟨20,24,30,by decide,by decide,by decide,24,20,by decide,by decide,by decide⟩
end Depacs
