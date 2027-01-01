import Std
-- Contributions in millionths of correlation. Allow all three to vary
-- independently by 900 millionths from their rounded estimates.
theorem hub_weight_gap (anc modern between : Int)
    (a : anc ≤ -5868 + 900) (m : modern ≤ 2117 + 900)
    (b : between ≤ 765 + 900) : anc + modern + between < 0 := by omega
