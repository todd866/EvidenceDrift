namespace Disclosure

-- A disclosure adds another checkable claim without changing prior results.
-- Under a paper-level any-flag rule it can never erase a previous flag.
def flagged (xs : List Bool) := true ∈ xs

theorem monotone (xs ys : List Bool) (h : flagged xs) : flagged (xs ++ ys) := by
  exact List.mem_append.mpr (Or.inl h)

-- If k unresolved cells remain fixed, adding clean entries reduces the
-- probability of a hit under a one-entry sample. Cross-multiplied rates.
theorem dilution (n k extra : Nat) (hk : 0 < k) (he : 0 < extra) :
    k * n < k * (n+extra) := by
  rw [Nat.mul_add]
  exact Nat.lt_add_of_pos_right (Nat.mul_pos hk he)

-- A one-entry audit can reward dilution, while all-entry any-hit
-- penalises revealing a previously unobserved discrepancy.
theorem selective (shown hidden : List Bool) (clean : ¬ flagged shown)
    (bad : flagged hidden) : ¬ flagged shown ∧ flagged (shown ++ hidden) :=
  ⟨clean, List.mem_append.mpr (Or.inr bad)⟩

-- Payoffs in common denominator units. Disclosure benefit b is received
-- regardless of flag. p of m equally weighted outcomes incur cost c.
theorem prefer_silence (b p m c : Nat) (hp : p ≤ m) :
    m*c > m*b + (m-p)*c ↔ p*c > m*b := by
  have h : m*c = p*c + (m-p)*c := by
    rw [← Nat.add_mul, Nat.add_sub_of_le hp]
  omega
end Disclosure
