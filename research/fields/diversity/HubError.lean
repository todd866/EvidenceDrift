namespace HubError
-- T scores scaled by 100000. Cross-multiply to bound the western
-- fraction (h-t)/(h-s) even at the edges of the rounding intervals.
theorem mixture_c (h t s : Int)
    (a : 55025 ≤ h ∧ h ≤ 55035) (b : 54215 ≤ t ∧ t ≤ 54225)
    (c : 51765 ≤ s ∧ s ≤ 51775) :
    0 < h - s ∧ 1000 * (h - t) < 252 * (h - s) := by omega

-- At least 105 more correct calls in one orientation out of 500.
theorem reversal : 988 * 500 / 1000 - 778 * 500 / 1000 = 105 := by decide
-- All eligible recipes obey 2*(W-75) ≤ 3*B. Closure under weighted addition.
theorem preserve (w b x y a c : Nat) (hw : 2*w ≤ 3*b) (hx : 2*x ≤ 3*y) :
    2*(a*w+c*x) ≤ 3*(a*b+c*y) := by
  have i := Nat.mul_le_mul_left a hw
  have j := Nat.mul_le_mul_left c hx
  simp only [Nat.mul_left_comm a 2, Nat.mul_left_comm a 3] at i
  simp only [Nat.mul_left_comm c 2, Nat.mul_left_comm c 3] at j
  simp only [Nat.mul_add]
  omega

end HubError
