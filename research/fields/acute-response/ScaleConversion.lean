namespace ScaleConversion

-- For equal arm sizes k, replacing each SD by sqrt(k) times itself
-- multiplies pooled variance by k. If the computed g is then squared,
-- the identity below is its division-free numerator relation.
theorem sameN (k a b : Nat) :
    (k-1)*(k*a)+(k-1)*(k*b) = k*((k-1)*a+(k-1)*b) := by
  rw [Nat.mul_add, Nat.mul_left_comm (k-1) k a, Nat.mul_left_comm (k-1) k b]

-- A rounded mean times n must lie within n / 200 of an integer total.
theorem noIntegerTotal (s : Nat) :
    ¬ (3700*15 ≤ 200*s+15 ∧ 200*s ≤ 3700*15+15) ∧
    ¬ (11166*15 ≤ 200*s+15 ∧ 200*s ≤ 11166*15+15) ∧
    ¬ (12442*44 ≤ 200*s+44 ∧ 200*s ≤ 12442*44+44) := by omega
end ScaleConversion
