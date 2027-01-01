-- If at most 27 months of a 324-month uniform arrival window are
-- unavailable, at least eleven twelfths remain.
theorem remaining_window (wait : Nat) (h : wait ≤ 27) :
    12 * (324 - wait) ≥ 11 * 324 := by omega

-- In units of one tenth of the population. Departures from diving
-- consist of newcomer replacements and vacancies filled locally.
theorem local_slots (incoming direct promoted : Nat)
    (h : direct + promoted ≤ incoming) :
    (incoming * 10 - direct - promoted) + promoted + direct = 10 * incoming ∧
    direct + promoted ≤ incoming := by omega
