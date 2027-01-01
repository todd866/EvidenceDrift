-- If two matched counts lie in these bounds, the ordering survives
-- every selection of windows in the specified family.
theorem equalCellGap (nearby inland : Nat) (a : nearby ≤ 12) (b : 72 ≤ inland) :
    nearby + 60 ≤ inland := by omega

-- Marginal advantages need not distinguish the two strips in every map.
theorem pairedOverlap (nearOnly both inlandOnly neither : Nat)
    (a : nearOnly + both = 52) (b : inlandOnly + both = 72)
    (c : nearOnly + both + inlandOnly + neither = 88) :
    36 ≤ both := by omega
