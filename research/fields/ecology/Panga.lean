import Std
namespace Panga

-- Equal volume unit throughout. Compare Layer 9 with Layer 10 by cross multiplication.
theorem common (v9 v10 : Int) (_h : 0 < v9) (_k : 0 < v10) :
    (15 * v10 > 3 * v9 ↔ v9 < 5 * v10) := by omega

-- Printed full volumes in hundredths of a cubic metre.
-- Smallest number of Layer 10 cones removed to reverse its density advantage
-- when the excavated volumes are held fixed.
theorem sensitivity (lost : Int) (_h : 0 ≤ lost) (_u : lost ≤ 29) :
    ((29-lost)*203 < 15*230 ↔ 13 ≤ lost) := by omega

theorem ordering : 13 > 1 ∧ 13+2 < 1+28 ∧ 15*230 < 29*203 ∧
    736*152 > 478*135 ∧ 273*152 > 140*135 := by decide
end Panga
