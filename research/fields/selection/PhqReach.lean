namespace PhqReach
-- Closed envelopes in units of one half percentage point.
-- Same positive-outcome denominator, adding a second screen by OR.
theorem sensitivity (n old added : Nat) (hn : 0 < n)
    (h : 107*n ≤ 200*old) (k : 200*(old+added) ≤ 97*n) : False := by omega

-- Same set of alerts, cumulative outcome by 90 days nested in 180 days.
theorem predictiveValue (n early later : Nat) (hn : 0 < n)
    (h : 25*n ≤ 200*early) (k : 200*(early+later) ≤ 23*n) : False := by omega

-- Earlier recorded contact and recorded screen flags are distinct.
theorem reach : 499 + 546 = 1045 ∧ 292 + 207 = 499 ∧
    292 * 100 < 28 * 1045 ∧ 499 * 100 < 48 * 1045 := by decide
end PhqReach
