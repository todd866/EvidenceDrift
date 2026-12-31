import Std
namespace Tides

-- a/d is E|X-Y|. Assume the second-moment bound from iid draws.
-- Improvement from selecting the better patch is a/(2*d).
theorem two (a d : Nat) (positive : 0 < d)
    (bound : a^2 ≤ 2*221^2*d^2) :
    180*a < 2*25*(1492-141)*d := by
  have h : a < 313*d := by
    apply Classical.byContradiction
    intro hn
    have le : 313*d ≤ a := by omega
    have sq := Nat.pow_le_pow_left le 2
    rw [Nat.mul_pow] at sq
    have pos : 0 < d^2 := Nat.pow_pos positive
    omega
  omega

-- With both opportunities, once the tide takes h hours,
-- only the remaining hours enjoy an uplift of g per hour.
theorem overlap (h g : Nat) (valid : h ≤ 180) :
    h*1492 + (180-h)*(141+g) + h*g =
    180*141 + h*1351 + 180*g := by
  rw [Nat.mul_add, ← Nat.add_assoc]
  have hg : (180-h)*g + h*g = 180*g := by
    rw [← Nat.add_mul, Nat.sub_add_cancel valid]
  omega
end Tides
