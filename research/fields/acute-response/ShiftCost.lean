namespace ShiftCost

-- Use thousandths of one QALY. Even allowing both rounding endpoints
-- the arms cannot produce the reported positive increment.
theorem inconsistent (usual dbt delta : Int)
    (hu : 4175 ≤ usual) (hd : dbt ≤ 4175) (hi : 5 ≤ delta) :
    dbt - usual ≠ delta := by omega

-- At £30k/QALY each thousandth is worth £30. Allow an increment
-- up to 15 thousandths and round incremental cost down to £1798.
theorem netLoss (delta cost : Int) (hq : delta ≤ 15) (hc : 1798 ≤ cost) :
    30 * delta - cost ≤ -1348 := by omega

theorem costMismatch (ft usual inc : Int)
    (hf : ft ≤ 1156450) (hu : 1102950 ≤ usual) (hi : 126150 ≤ inc) :
    ft - usual ≠ inc := by omega
end ShiftCost
