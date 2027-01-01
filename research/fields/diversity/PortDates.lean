namespace PortDates
-- First dates in hundredths of a generation with other Bajo excluded.
theorem matched (d k : Int)
    (row : (d = 2402 ∧ k = 2338) ∨ (d = 3077 ∧ k = 3329)) :
    -64 ≤ k-d ∧ k-d ≤ 252 ∧ k-d < 3329-2402 := by omega

-- Whole generations. Treat printed ranges as independent choices of endpoints.
theorem earlier (c d k : Int)
    (row : (58 ≤ c ∧ d ≤ 27 ∧ k ≤ 27) ∨ (61 ≤ c ∧ d ≤ 35 ∧ k ≤ 37)) :
    d + 24 ≤ c ∧ k + 24 ≤ c := by omega

-- Squared margin for two SE scenarios in hundredths, multiplier 1.96.
theorem independent :
    (1387*100)^2 < 196^2 * (576^2 + 456^2) := by decide
theorem correlated :
    (1387*100)^2 > 196^2 * (576^2 + 456^2 - 576*456) := by decide
end PortDates
