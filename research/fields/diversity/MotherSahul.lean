import Std
namespace MotherSahul
-- Ages in years before present. The strict comparison requires the
-- relevant splits to have occurred before the hypothetical crossing.
theorem timing (arrival p8 p11 s m : Nat) (a : arrival ≤ 49422)
    (b : 52990 ≤ p8) (c : 56090 ≤ p11) (d : 50680 ≤ s) (e : 59910 ≤ m) :
    arrival < p8 ∧ arrival < p11 ∧ arrival < s ∧ arrival < m := by omega

-- These counts presume disjoint maternal paths, not a simultaneous voyage.
theorem paths (p8 p11 otherP s o m14 m1516 : Nat)
    (a : 2 ≤ p8) (b : 2 ≤ p11) (c : 4 ≤ otherP)
    (d : 2 ≤ s) (e : 1 ≤ o) (f : 1 ≤ m14) (g : 2 ≤ m1516) :
    14 ≤ p8+p11+otherP+s+o+m14+m1516 := by omega
end MotherSahul
