import Std
namespace Hearths

-- Weights are tenths of a gram. Add missing fragments to A without
-- reducing the measured mass. A tie with C then requires at least 4830.
theorem fragments (extra mass : Nat)
    (tie : (51634 + mass)*1670 ≤ 13206*(1700 + extra)) :
    4830 ≤ extra := by omega

-- Remove 16 objects from A, including eleven cores at 73.1 g on average.
-- h is total hammerstone weight in tenths of a gram.
theorem heavy (h : Nat) :
    (51634 - 8041 - h)*1670 ≤ 13206*(1700-16) ↔ 30277 ≤ h := by omega

-- A lower bound survives even when the light column gets all loose
-- mass and the middle column all nine unplaced counts.
theorem middle (m n : Nat) (mass : m ≤ 583) (count : n ≤ 9) :
    (3909+m)*(1234+n) < 16673*356 := by
  have a := Nat.mul_le_mul (Nat.add_le_add_left mass 3909) (Nat.add_le_add_left count 1234)
  omega
end Hearths
