namespace SoqTrade

-- On an integer scale, a block of v visits each retaining a fraction
-- a/b of the previous share has the same cumulative multiplier as
-- one visit retaining a^v / b^v, for any number of periods.
theorem regroup (a b visits periods : Nat) :
    a ^ (visits * periods) = (a ^ visits) ^ periods ∧
    b ^ (visits * periods) = (b ^ visits) ^ periods := by
  exact ⟨Nat.pow_mul _ _ _, Nat.pow_mul _ _ _⟩

-- Pulliyar row: 10 parts per thousand of all ancestry, 10/135
-- of the two smaller shares together, strictly between 7% and 8%.
theorem denominators :
    10 * 100 = 1 * 1000 ∧ 7 * (125+10) < 10 * 100 ∧
    10 * 100 < 8 * (125+10) := by decide

end SoqTrade
