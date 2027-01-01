-- Launch dates within the same first week of March.
theorem transfer (start lag : Nat) :
    (∃ next : Nat, next ≤ 7 ∧ start + 3 + lag ≤ next) ↔
      start + lag ≤ 4 := by
  constructor
  · rintro ⟨n, hn, h⟩
    omega
  · intro h
    exact ⟨7, Nat.le_refl _, by omega⟩

-- Number of days from March 1 to September 1 is 184.
theorem elapsed (start finish : Nat) (s : start ≤ 4) (f : 1 ≤ finish) :
    start + 183 ≤ 184 + finish + 2 := by omega

-- Per 56 equal groups, at most 40 groups can contain ineligible starts.
theorem first_landfall (unit success eligibleHit : Nat)
    (rate : 1747 * 56 * unit ≤ 2000 * success)
    (cap : eligibleHit ≤ 16 * unit)
    (outside : success ≤ eligibleHit + 40 * unit) :
    17832 * unit ≤ 2000 * eligibleHit ∧ eligibleHit ≤ 16 * unit := by
  omega
