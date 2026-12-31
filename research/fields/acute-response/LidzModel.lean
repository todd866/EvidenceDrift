import Std
namespace LidzModel
-- Squared OLS bound after scaling beta, t and unexplained fraction by 10000.
theorem raceConflict (b t u df : Nat)
    (hb : b ≤ 1885) (ht : 31850 ≤ t) (hu : 5665 ≤ u) (hd : df ≤ 161)
    (ols : t*t*u ≤ b*b*df*10000) : False := by
  have lo := Nat.mul_le_mul (Nat.mul_le_mul ht ht) hu
  have hi := Nat.mul_le_mul_right 10000 (Nat.mul_le_mul (Nat.mul_le_mul hb hb) hd)
  exact (by decide : ¬ (31850*31850*5665 ≤ 1885*1885*161*10000))
    (Nat.le_trans lo (Nat.le_trans ols hi))
end LidzModel
