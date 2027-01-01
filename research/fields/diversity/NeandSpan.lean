import Std
-- Contributions measured in basis points. Equal contributions at
-- symmetric offsets match the total and the first time moment.
theorem symmetric_contact (centre offset : Int) :
    25 * (centre - offset) + 25 * (centre + offset) = 50 * centre := by omega

-- On an interval of half-width 10,000 years, a symmetric offset of
-- 5773 to 5774 years brackets the continuous uniform variance.
theorem contact_variance :
    3 * 5773^2 < 10000^2 ∧ 10000^2 < 3 * 5774^2 := by decide
