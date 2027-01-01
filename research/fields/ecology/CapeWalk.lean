-- If at least 77% of a footprint is wet, reclassifying fewer than 27%
-- of all pixels from wet to dry cannot leave a dry majority.
theorem majorityMargin (wet dry removed : Nat)
    (share : 77*(wet+dry) ≤ 100*wet)
    (small : 100*removed < 27*(wet+dry)) :
    dry+removed < wet-removed := by omega
