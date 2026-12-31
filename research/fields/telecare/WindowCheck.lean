import Std
namespace StrokeWindow
-- k later cases. Given the necessary variance bounds derived in WINDOW.md
-- in twentieths of a month, these are the exact integer consequences.
theorem minimum (a b : Nat)
    (ha : (31-a)*817^2 ≤ a*1023^2)
    (hb : (30-b)*743^2 ≤ b*839^2) :
    13 ≤ a ∧ 14 ≤ b ∧ 27 ≤ a+b := by
  simp only [show (817:Nat)^2 = 667489 by decide, show (1023:Nat)^2 = 1046529 by decide, show (743:Nat)^2 = 552049 by decide, show (839:Nat)^2 = 703921 by decide] at ha hb
  omega
-- For the same time and reference event these two readings do not
-- overlap except at the exact boundary when both include equality.
theorem boundary (days threshold : Nat)
    (early : days ≤ threshold) (late : threshold ≤ days) :
    days = threshold := by omega

-- Patient-level routing difference at score eight persists after time is resolved.
theorem cutoff (score : Nat) :
    (7 < score ∧ ¬ 8 < score) ↔ score = 8 := by omega
end StrokeWindow
