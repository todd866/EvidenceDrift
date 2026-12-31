import Std
namespace EpTransfer

-- x and y count positives on both instruments in peer and usual care.
theorem separation (x y : Nat) (hx : x ≤ 14) (hy : y ≤ 23) :
    3885 ≤ (78-y)*283 - (40-x)*292 ∧
    (78-y)*283 - (40-x)*292 ≤ 14482 := by omega

-- A sensitivity and false positive probability each >= 16%
-- cannot mix to give exactly 30/215, regardless of case count.
theorem floor (cases noncases se fp : Nat)
    (n : cases + noncases = 215) (s : 16 ≤ se) (f : 16 ≤ fp) :
    30*100 < se*cases + fp*noncases := by
  have a := Nat.mul_le_mul_right cases s
  have b := Nat.mul_le_mul_right noncases f
  omega
end EpTransfer
