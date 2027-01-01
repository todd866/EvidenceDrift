-- Two points for a larger cave shell and one for a tie.
-- Each additional natural shell can cost at most 2*n points.
theorem survivesLoss (n total before after k : Nat)
    (margin : n * total + 2 * n * k < before)
    (loss : before ≤ after + 2 * n * k) :
    n * total < after := by omega

theorem crossing : 11967 < 272 * 44 ∧ 272 * 44 < 11976 ∧
    11961 < 272 * 44 ∧ 272 * 44 < 11973 := by decide
