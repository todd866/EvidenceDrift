namespace BajoLinks
-- Displayed thousandths. K,D,C are distances to a common reference.
theorem reversal (k d c : Int) :
    (22-k-c < 14-d-c ∧ 25-d-k < 14-d-c) ↔
    (8 < k-d ∧ 11 < k-c) := by omega

-- Double the thousandths scale to bound error by one half-step per term.
theorem robust (shown actual e₁ e₂ e₃ e₄ : Int)
    (margin : 2 < shown)
    (h : actual = 2*shown + e₁ - e₂ - e₃ + e₄)
    (a : -1 ≤ e₁) (b : e₂ ≤ 1) (c : e₃ ≤ 1) (d : -1 ≤ e₄) :
    0 < actual := by omega

theorem sampleTotals : 18 + 23 + 32 = 73 ∧ 18 + 23 + 6 = 47 := by decide
end BajoLinks
