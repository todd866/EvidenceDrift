namespace WindWeek
-- Scaled by 100000. Each printed mean rounds to four decimal places.
-- Window minus annual above two and window minus month below 0.04.
theorem later (annual month week : Int)
    (a : annual ≤ -44345) (b : 158995 ≤ month)
    (c : 162235 ≤ week) (d : week ≤ 162245) :
    200000 < week-annual ∧ week-month < 4000 := by omega
-- Applying a one-year decision to each other year gives 12 controls per year.
theorem controlPairs : 13 * 13 - 13 = 156 := by decide
end WindWeek
