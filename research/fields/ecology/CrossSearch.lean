namespace CrossSearch

-- Under independent draws, each of six orders per distinct triple
-- contributes the same product. Compare reciprocal success rates.
theorem afterBoth :
    8 * (12 * 188^2 * 109) < 738^3 ∧
    738^3 < 9 * (12 * 188^2 * 109) := by decide

theorem untouchedBranch :
    21000 * (6 * 10 * 8 * 6) < 393^3 ∧
    393^3 < 21077 * (6 * 10 * 8 * 6) := by decide
end CrossSearch
