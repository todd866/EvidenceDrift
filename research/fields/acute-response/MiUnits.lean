import Std

namespace MiUnits
-- One report can supply at most one new trial here. The two repeat
-- reports and one registry supply none beyond the five remaining rows.
structure Sources where
  mind : Nat
  strik : Nat
  enrichd : Nat
  sadhart : Nat
  unresolved : Nat
  limits : mind ≤ 1 ∧ strik ≤ 1 ∧ enrichd ≤ 1 ∧ sadhart ≤ 1 ∧ unresolved ≤ 1

def total (s : Sources) :=
  s.mind + s.strik + s.enrichd + s.sadhart + s.unresolved

theorem ceiling (s : Sources) :
    total s ≤ 5 ∧ (s.unresolved = 0 → total s ≤ 4) := by
  have := s.limits
  unfold total
  omega

-- Hundredths of a percent of the published weight attached to each pair.
theorem paired : 1295 + 1295 + 1158 + 1206 = 4954 := by decide
end MiUnits
