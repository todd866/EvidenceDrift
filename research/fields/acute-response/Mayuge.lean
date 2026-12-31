namespace Mayuge

-- Counts and raw score totals. Means rounded to hundredths.
theorem control (early late earlyOnly lost entered improved : Nat)
    (e : 3009 * 129 ≤ 200 * early)
    (l : 200 * late ≤ 2195 * 132)
    (attrition : earlyOnly + 132 ≤ 144)
    (limit : lost ≤ 27 * earlyOnly)
    (account : early + entered ≤ late + lost + 27 * improved) :
    late + lost + 169 ≤ early + entered ∧ 7 ≤ improved := by
  omega

-- A witness with unchanged paired treatment scores. Seven new scores
-- can supply the entire increase in the aggregate. See Python for rows.
theorem possible :
    129 + 7 ≤ 148 ∧ 129 - 5 + 7 = 131 ∧
    355 * 129 ≤ 200 * 230 ∧ 200 * 230 ≤ 357 * 129 ∧
    637 * 131 ≤ 200 * (230 + 6*27 + 26) ∧
    200 * (230 + 6*27 + 26) ≤ 639 * 131 := by decide
end Mayuge
