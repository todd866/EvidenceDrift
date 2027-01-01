import Std
namespace HospitalDeath

-- Equal target arm sizes and equal selected counts. Counts refer to survival
-- at a fixed horizon, not hazards. a and b are observed survivor counts.
def RobustLead (a b unseen : Nat) : Prop :=
  ∀ x y : Nat, x ≤ unseen → y ≤ unseen → b + y < a + x

theorem exact_threshold (a b unseen : Nat) :
    RobustLead a b unseen ↔ b + unseen < a := by
  constructor
  · intro h
    simpa using h 0 unseen (Nat.zero_le _) (Nat.le_refl _)
  · intro h x y hx hy
    omega

theorem reversal (a b selected unseen : Nat)
    (ha : a ≤ selected) (hb : b ≤ selected) (gap : selected < unseen) :
    b + 0 < a + unseen ∧ a + 0 < b + unseen := by
  omega

end HospitalDeath
