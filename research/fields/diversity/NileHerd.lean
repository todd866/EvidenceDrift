namespace NileHerd

-- Variances and twice the covariance in a common integer scale.
-- If the sum variance is at most 1/145 of the two marginal
-- variances added together, the contrast SE is at least 17x.
theorem contrast (a b twiceCov s d : Int)
    (sumVar : s = a + b + twiceCov)
    (diffVar : d = a + b - twiceCov)
    (bound : 145 * s ≤ a + b) : 289 * s ≤ d := by omega

theorem coverage (e l both : Nat)
    (first : e + both = 19) (second : l + both = 20)
    (overlap : both = 15) : e = 4 ∧ l = 5 ∧ e + l + both = 24 := by omega

end NileHerd
