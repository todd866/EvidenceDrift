-- Correct first offers = stick in stick task + either tool in straw
-- task - stick in straw task. Allow an error of two per boundary.
theorem visibilityOrder (a b c d e f g h i : Int)
    (first : 39 ≤ a ∧ 59 ≤ b ∧ c ≤ 20)
    (screen : d ≤ 38 ∧ e ≤ 67 ∧ 29 ≤ f)
    (again : 43 ≤ g ∧ 64 ≤ h ∧ i ≤ 21) :
    d + e - f + 2 ≤ a + b - c ∧ d + e - f + 10 ≤ g + h - i := by
  omega
