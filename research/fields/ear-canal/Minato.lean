import Std
namespace Minato

-- Tibial areas in tenths of mm^2, polar moments in mm^4.
-- IV has more section area but a lower moment than the female mean.
theorem tibia :
    1930 > 1788 ∧ 12750 < 15570 ∧
    12750 * 1788^2 < 15570 * 1930^2 := by decide

-- Same reference, opposite ordering after taking out uniform scale.
theorem femur :
    18930 < 26760 ∧
    18930 * 2740^2 > 26760 * 2300^2 := by decide

-- Multiplying area by k and polar moment by k^2 leaves J/A^2
-- unchanged where defined. Expressed without division.
theorem scale (a j k : Nat) :
    (j * k^2) * a^2 = j * (a*k)^2 := by
  rw [Nat.mul_pow, Nat.mul_assoc, Nat.mul_comm (k^2)]
end Minato
