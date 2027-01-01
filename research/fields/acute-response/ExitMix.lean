import Std

namespace ExitMix
-- Signed active-minus-control differences after multiplying through
-- by a common positive denominator. k is in those same scaled units.
theorem offset (total side other k : Int)
    (partitionEq : total = side + other)
    (fav : total < -k) (adverse : k < side) : other < -(2*k) := by
  omega

-- Missing reasons and missing denominators are separate uncertainties.
theorem possibleCounts (c : Nat) :
    (∃ r d : Nat, r ≤ 7 ∧ d ≤ 39 ∧ c = 88 + r + d) ↔
      88 ≤ c ∧ c ≤ 134 := by
  constructor
  · rintro ⟨r,d,hr,hd,hc⟩
    omega
  · intro h
    exact ⟨min 7 (c-88),c-88-min 7 (c-88),by omega⟩
end ExitMix
