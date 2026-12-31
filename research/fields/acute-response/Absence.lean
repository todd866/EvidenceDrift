import Std

namespace Absence
-- Hours in thousandths. The two day means times eight are -4600 and +1400.
theorem earlyMatch : (38000 : Int) - 42600 = -4600 ∧
    (38000 : Int) - 36600 = 1400 := by decide

-- Allow half a last printed unit for each hour mean and day mean.
-- Eight times 0.0005 days is 0.004 hours. No common reference can
-- generate the review's contrast from the later pair of means.
theorem laterImpossible (ref a b : Int)
    (ha : 41050 ≤ a ∧ a ≤ 41150) (hb : 39850 ≤ b ∧ b ≤ 39950) :
    ¬ ((-4604 ≤ ref-a ∧ ref-a ≤ -4596) ∧ (1396 ≤ ref-b ∧ ref-b ≤ 1404)) := by
  omega

-- Same observed work hours can imply unequal sickness absence.
-- Scheduled hours = hours worked + sick hours in this restricted example.
theorem schedule (estimate : Nat → Nat) (worked : Nat) :
    ¬ (∀ planned sick : Nat, planned = worked + sick → estimate worked = sick) := by
  intro h
  have a := h worked 0 rfl
  have b := h (worked+8) 8 rfl
  omega
end Absence
