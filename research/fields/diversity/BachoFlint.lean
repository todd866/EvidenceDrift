import Std

-- Each identified group is partitioned into early and remaining pieces.
-- The primary and subprimary subset need not have been dated separately.
theorem overlapBound (n e p both : Nat)
    (early : both ≤ e) (dep : both ≤ p) (capacity : e + p ≤ n + both) :
    e + p - n ≤ both ∧ both ≤ min e p := by omega

theorem combined (x y z : Nat)
    (g11 : 587 + 52 ≤ 598 + x ∧ x ≤ 52)
    (g13 : 203 + 26 ≤ 208 + y ∧ y ≤ 26)
    (g33 : z ≤ 30) :
    62 ≤ x + y + z ∧ x + y + z ≤ 108 := by omega

theorem majority (extra : Nat) :
    2424 < 2 * (1008 + extra) ↔ 205 ≤ extra := by omega
