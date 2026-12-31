import Std
namespace Partners

-- Inventory identity. Lost units include spoilage and unusable carryover.
theorem ceiling (extra opening remaining used lost : Nat)
    (ledger : opening + extra = used + remaining + lost)
    (empty : opening = 0) : used ≤ extra := by omega

-- One-to-one links cannot cover more than either side.
theorem simultaneous (donors recipients served : Nat)
    (a : served ≤ donors) (b : served ≤ recipients) :
    served ≤ min donors recipients := by omega

-- Counts in thirds of an estimated animal. A half-replacement target
-- requires these opening stocks or equivalent outside contributions.
theorem outside (c s usedC usedS : Nat)
    (land : usedC ≤ c + 4344) (sea : usedS ≤ s + 10907)
    (targetC : 15903 ≤ 2*usedC) (targetS : 37622 ≤ 2*usedS) :
    3608 ≤ c ∧ 7904 ≤ s := by omega

theorem missed : 185 - 114 = 71 ∧ 114 - 54 = 60 ∧ 54 - 34 = 20 := by decide
end Partners
