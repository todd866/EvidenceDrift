import Std
namespace Pathways

-- Integer millionths. Under two-test Hochberg both pass at max ≤ .05,
-- otherwise only the smaller can pass at ≤ .025.
def earlyHochberg (early late : Nat) : Prop :=
  (early ≤ 50000 ∧ late ≤ 50000) ∨ (early ≤ late ∧ early ≤ 25000)

theorem early_robust (early late : Nat) (he : early < 25000) :
    earlyHochberg early late ∧ early < 27000 := by
  unfold earlyHochberg
  omega

theorem both_depend_on_late (early late : Nat) (he : early < 25000) :
    (early ≤ 50000 ∧ late ≤ 50000) ↔ late ≤ 50000 := by
  omega

-- Margins alone do not determine an active comparison. For fixed marginal
-- standard errors s,t, the difference variance is s²+t²−2cov.
theorem shared_control (s t a b : Int) (h : a < b) :
    s*s + t*t - 2*b < s*s + t*t - 2*a := by
  omega
end Pathways
