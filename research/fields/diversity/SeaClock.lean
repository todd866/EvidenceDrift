import Std
namespace SeaClock

-- A failed lead implies a tail event for either a target or a comparator.
theorem failed_lead (target comparator threshold lead : Nat)
    (h : target ≤ comparator + lead) :
    target ≤ threshold + lead ∨ threshold < comparator := by omega

-- Conditional on the supplied upper bounds in millionths and a union bound.
theorem tail_budget (x y z failure : Nat)
    (h : failure ≤ x+y+z) (a : x ≤ 5401) (b : y ≤ 342)
    (c : z ≤ 12159) : failure < 18000 := by omega
end SeaClock
