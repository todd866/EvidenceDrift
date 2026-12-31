import Std
namespace DepressionNegatives

-- Express QALYs in millionths and currency in millionths of a unit.
-- A QALY loss makes the saving required to accept the policy increase with k.
theorem switch (k loss small large : Int) :
    (small - k * loss < 0 ∧ large - k * loss > 0) ↔
    small < k * loss ∧ k * loss < large := by omega

-- Row 21. A loss of .020 or .024 rounds to .02.
theorem eveleigh :
    57 - (80: Int)*20 < 0 ∧ 1631 - (80: Int)*20 > 0 ∧
    57 - (80: Int)*24 < 0 ∧ 1631 - (80: Int)*24 < 0 := by decide

-- Row 51, three months. Even the low end of the rounded gain
-- covers the higher of the two costs at the Goa benchmark.
theorem goa (gain cost : Int) (g : gain ≥ 4500) (c : cost ≤ 46500000) :
    16060*gain-cost > 0 := by omega

-- The S8 point lies above both endpoints even if their order is swapped.
theorem followup (point upper : Int) (p : 10500 ≤ point) (h : upper ≤ 6500) :
    point > upper := by omega
end DepressionNegatives
