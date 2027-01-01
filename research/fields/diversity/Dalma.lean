namespace Dalma

-- Calendar dates in integer years. The six directed differences
-- all fit the tolerance exactly when the third date fits the
-- intersection and the shared pair already fits.
theorem threeDates (a b c r : Int) :
    (a-b ≤ r ∧ b-a ≤ r ∧ a-c ≤ r ∧ c-a ≤ r ∧ b-c ≤ r ∧ c-b ≤ r) ↔
    (a-b ≤ r ∧ b-a ≤ r ∧ max a b - r ≤ c ∧ c ≤ min a b + r) := by
  omega

end Dalma
