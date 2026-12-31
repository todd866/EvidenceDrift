import Std

-- Multiply variances by 10,000. Use floor of the scaled total SS
-- since both bounding expressions below are integers. Within either group SD <= 1.95.
-- Mean gap <= 0.90. Between-group variance <= 0.90^2/4.
-- N/(N-1) <= 2 covers even conversion from population to sample
-- on the between term. Within sample SS uses N-2 degrees of freedom.
theorem incompatible_sample_sd (n ss : Nat) (enough : 2 ≤ n)
    (withinBetween : ss ≤ (n-2)*195^2 + n*2025)
    (printed : (n-1)*235^2 ≤ ss) : False := by omega

theorem incompatible_population_sd (n ss : Nat) (enough : 2 ≤ n)
    (withinBetween : ss ≤ n*195^2 + n*2025)
    (printed : n*235^2 ≤ ss) : False := by omega
