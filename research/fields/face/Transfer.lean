import Std
namespace Transfer

-- CT1500, height 25. Units of 1e-5. Subtracting two rounded
-- totals costs at most one unit per height. Weight uniformly within bands.
theorem crossing (gain loss : Nat)
    (g₁ : 547764 ≤ gain) (g₂ : gain ≤ 547768)
    (l₁ : 7515951 ≤ loss) (l₂ : loss ≤ 7515961) :
    845 * 5 * gain < 155 * 2 * loss ∧
    154 * 2 * loss < 846 * 5 * gain := by omega

-- At fixed overall exposure, the net benefit increases with the high share.
theorem persists (high total later gain loss : Nat)
    (inc : high ≤ later)
    (win : (total-high)*2*loss < high*5*gain) :
    (total-later)*2*loss < later*5*gain := by
  apply Nat.lt_of_le_of_lt (Nat.mul_le_mul_right loss
    (Nat.mul_le_mul_right 2 (Nat.sub_le_sub_left inc total)))
  exact Nat.lt_of_lt_of_le win (Nat.mul_le_mul_right gain (Nat.mul_le_mul_right 5 inc))

end Transfer
