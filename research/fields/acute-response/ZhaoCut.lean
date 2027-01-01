import Std
namespace ZhaoCut
/- Scale by 1000 times an arbitrary positive common denominator k.
   For any one observation the sum of squares contains its squared
   deviation and a nonnegative remainder. The cap allows divisor n. -/
theorem below (x mean cutoff : Int) (k rest : Nat)
    (pos : 0 < k)
    (hm : mean ≤ 4565 * (k : Int))
    (hc : 7265 * (k : Int) ≤ cutoff)
    (variance : (x - mean).toNat ^ 2 + rest ≤ 8 * (835 * k)^2) :
    x < cutoff := by
  apply Classical.byContradiction
  intro h
  have hd : 2700 * k ≤ (x - mean).toNat := by omega
  have hs := Nat.mul_le_mul hd hd
  have hp := Nat.mul_pos pos pos
  simp only [Nat.mul_mul_mul_comm 2700 k 2700 k] at hs
  rw [Nat.pow_two, Nat.pow_two, Nat.mul_mul_mul_comm 835 k 835 k] at variance
  omega

theorem count_cap (well other : Nat)
    (wellBelow : well = 0) (remaining : other ≤ 54 + 40) :
    (well + other) * 1000 < 989 * 102 := by omega

/- If the same total lies in both conservative rounding intervals, the
   scaled distances between their centres cannot exceed their widths. -/
theorem plasma_totals (total k : Int) (pos : 0 < k)
    (gender : total ≤ (10 * (72 * 534 + 30 * 570) + 5 * 102) * k)
    (grade : (10 * (8 * 456 + 54 * 498 + 40 * 648) - 5 * 102) * k ≤ total) :
    False := by omega
end ZhaoCut
