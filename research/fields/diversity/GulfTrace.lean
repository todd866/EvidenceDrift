import Std
-- With k identifiable endpoints, an undirected complete graph can expose
-- no more than k choose 2 distinct two-ended links.
theorem fewEndpoints (k : Nat) (h : k ≤ 1) : k * (k - 1) = 0 := by
  have e : k - 1 = 0 := by omega
  rw [e, Nat.mul_zero]
