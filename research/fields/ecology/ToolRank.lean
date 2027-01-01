-- Transfers obtained by the higher-ranking recipient minus those
-- obtained by the lower-ranking recipient. Pair order follows Table 1.
theorem deletingOnePair :
    (20 + 16 : Int) - (6 + 3) = 27 ∧
    (0 + 16 : Int) - (3 + 3) = 10 ∧
    (0 + 20 : Int) - (3 + 6) = 11 := by decide

theorem deletingSharedDonor :
    (0 + 20 + 16 : Int) - (3 + 6 + 3) = 24 ∧
    (0 : Int) - 3 = -3 := by decide

theorem requestGap : 61 + 67 + 46 + 8 = 176 + 6 := by decide
