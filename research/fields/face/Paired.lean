import Std
namespace Paired
-- An expanded region with the same count adds nobody.
theorem nested (orbital additional : Nat) (h : orbital + additional = orbital) :
    additional = 0 := by omega

-- k pairs have facial injury on both sides, with x and y left orbital
-- observations among them. The other facial injuries must hold the rest.
theorem matched (k x y : Nat) (hk : k ≤ 22)
    (hx : x ≤ k) (hy : y ≤ k) (a : x ≤ 17) (b : y ≤ 7)
    (v : 7 - y ≤ 22 - k) :
    x ≤ y + 15 ∧ y ≤ x + 7 ∧ (k = 22 → y = 7 ∧ x ≤ y + 10) := by omega

-- Fall reference decomposition in fractions of the entire sample.
theorem split (a b f g : Int) :
    (a-b)*g = b*(f-g) + (a*g-b*f) := by
  simp only [Int.sub_mul, Int.mul_sub, Int.mul_comm b f]
  omega
end Paired
