-- Within the shared records. If up to k additional vault hits have
-- unknown heel status they cannot change the overlap by more than k.
theorem missing_hits (observed extra k : Nat) (h : extra ≤ k) :
    observed ≤ observed + extra ∧ observed + extra ≤ observed + k := by
  omega

-- A closed window of 100 kb includes the closer two challengers only.
theorem switch_radius (r : Nat) (h : 100000 ≤ r) (u : r < 241607) :
    3769 ≤ r ∧ (100259 ≤ r ↔ 259 ≤ r - 100000) ∧ ¬241607 ≤ r := by
  omega

-- Even with arbitrary heel status for the nine and five missing
-- vault hits respectively, the chromosome 12 fraction exceeds chromosome 1.
theorem distinct_overlap (one twelve : Nat) (a : one ≤ 9) (b : twelve ≤ 5) :
    (100 + one) * 37 < (32 + twelve) * 174 ∧ 32 + twelve ≤ 37 := by
  omega
