namespace Paglicci
-- Equal-sized units of 86Sr. Each contributes its own scaled ratio.
theorem ceiling (land sea n m : Nat) (hl : land ≤ 80) (hs : sea ≤ 120) :
    n * land + m * sea ≤ (n + m) * 120 := by
  rw [Nat.add_mul]
  exact Nat.add_le_add (Nat.mul_le_mul_left n (by omega)) (Nat.mul_le_mul_left m hs)

theorem exceeds (n m : Nat) (h : 0 < n + m) :
    (n+m)*120 < (n+m)*121 := by omega
end Paglicci
