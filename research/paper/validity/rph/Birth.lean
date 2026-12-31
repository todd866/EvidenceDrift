namespace Birth

-- A favourable event. Cross-products in the two directly comparing trials.
-- Any nonzero nonnegative integer weighting preserves the direction.
theorem direct (w v : Nat) (h : 0 < w + v) :
    w * (63 * (421 - 186)) + v * (16 * (60 - 18)) <
    w * (186 * (231 - 63)) + v * (18 * (60 - 16)) := by
  omega

-- Every possible integer count consistent with rounding the combined rate.
theorem combined (k : Nat) (lo : 455 * 408 ≤ 1000 * k)
    (hi : 1000 * k < 465 * 408) :
    186 ≤ k ∧ k ≤ 189 ∧ 63 * (408 - k) < k * (231 - 63) := by
  omega

-- If a row-to-column odds ratio for a desirable event rounds to 0.526
-- then the row has the lower event fraction. No distributional assumption.
theorem direction (a b n m : Nat)
    (pos : 0 < b * (n-a))
    (upper : 2000 * (a * (m-b)) ≤ 1053 * (b * (n-a))) :
    a * m < b * n := by
  have l : a * (m-b) < b * (n-a) := by omega
  rw [Nat.mul_sub, Nat.mul_sub, Nat.mul_comm b a] at l
  omega

end Birth
