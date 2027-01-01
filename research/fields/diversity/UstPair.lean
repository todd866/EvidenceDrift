namespace UstPair

-- For discrete genetic lengths and separation d, an artificial break
-- loses at most d possible within-segment starting positions.
theorem cut (left right d : Nat) :
    (left - d) + (right - d) ≤ left + right - d ∧
    left + right - d ≤ (left - d) + (right - d) + d := by omega

-- At fixed total length of retained segments, increasing their count
-- raises count / (length minus count times cutoff), by cross multiplication.
theorem rate (n m length cutoff : Nat) (more : n < m)
    (room : m * cutoff < length) :
    n * (length - m * cutoff) < m * (length - n * cutoff) := by
  rw [Nat.mul_sub, Nat.mul_sub, ← Nat.mul_assoc, ← Nat.mul_assoc, Nat.mul_comm n m]
  have h := Nat.mul_lt_mul_of_pos_right more (show 0 < length by omega)
  have hn := Nat.mul_le_mul_left n (Nat.le_of_lt room)
  rw [← Nat.mul_assoc, Nat.mul_comm n m] at hn
  omega
end UstPair
