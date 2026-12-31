-- Total means printed to the dollar. Even the least favourable rounding
-- leaves higher spending among the patients outside the matched sample.
theorem outsideCost (bf qf bm qm : Int)
    (a : 2*bf ≥ 844*(2*13821-1)) (b : 2*qf ≤ 688*(2*13235+1))
    (c : 2*bm ≤ 397*(2*12810+1)) (d : 2*qm ≥ 397*(2*13693-1)) :
    (bf-bm)*291 > (qf-qm)*447 := by
  omega

theorem outsideED :
    (143-74 : Int)*291 < (189-87)*447 ∧
    (189-87 : Int)*447 - (143-74)*291 > 19*447*291/100 := by
  decide
