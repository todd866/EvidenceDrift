import Std
namespace Advice

theorem nominations (t : Int)
    (lo : 4149*67 ≤ 2000*t) (hi : 2000*t < 4151*67) : t = 139 := by omega

-- Rounded population SD and squared sum of adviser counts.
theorem squares (q : Int)
    (lo : 9111^2 * 67 * 67 ≤ 2000^2 * (67*q - 139^2))
    (hi : 2000^2 * (67*q - 139^2) < 9113^2 * 67 * 67) : q = 1679 := by
  omega

-- A learner with one distinct adviser is cut off under exactly one
-- single absence. With a backup it takes more than one.
theorem single (a b : Nat) (different : a ≠ b) (away : Nat) :
    ¬ (a = away ∧ b = away) := by omega
end Advice
