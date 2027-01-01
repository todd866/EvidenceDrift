-- Distances in metres. After three days, only three whole transfer days
-- remain between the earliest March 1 start and a March 7 departure.
theorem transfer_floor (sea transfer : Nat)
    (gap : 155600 ≤ sea + transfer) (limited : sea ≤ 64800) :
    3 * 30000 < transfer := by omega

-- At 20 km per day, more than 40 km and at most 60 km require exactly
-- three transfer days, leaving March 1 as the only possible first date.
theorem first_only (d day : Nat) (long : 40000 < d)
    (short : d ≤ 60000) (pos : 1 ≤ day) :
    (∃ n : Nat, d ≤ n * 20000 ∧ day + 3 + n ≤ 7) ↔ day = 1 := by
  constructor
  · rintro ⟨n, a, b⟩
    omega
  · intro h
    exact ⟨3, by omega, by omega⟩
