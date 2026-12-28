namespace WarningCapture

-- There are E future events and N other papers in a warning cohort.
-- A later index includes e of E and n of N. For positive denominators,
-- e / (e + n) exceeds E / (E + N) iff e / E exceeds n / N.
theorem enrichment_iff (E N e n : Nat) :
    E * (e + n) < e * (E + N) ↔ E * n < e * N := by
  rw [Nat.mul_add, Nat.mul_add, Nat.mul_comm E e]
  exact Nat.add_lt_add_iff_left

-- Even if every warning survives in the final index, the number A
-- already visible at baseline need not determine the number of hits.
-- Every feasible h gives an explicit partition into early and late cells.
theorem feasible_history (E N A h : Nat) (he : h ≤ E) (ha : h ≤ A)
    (hn : A ≤ h + N) :
    ∃ earlyOther lateEvent lateOther : Nat,
      h + earlyOther = A ∧ h + lateEvent = E ∧ earlyOther + lateOther = N := by
  exact ⟨A - h, E - h, N - (A - h), by omega⟩

end WarningCapture
