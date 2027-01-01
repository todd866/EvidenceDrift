namespace PairWindow

-- The overlap is forced by the margins and group count.
theorem overlap (aOnly bOnly both neither : Nat)
    (a : aOnly + both = 11) (b : bOnly + both = 8)
    (total : aOnly + bOnly + both + neither = 12) :
    both = 7 + neither := by omega

-- Equal independent choices give six mixed sequences among eight.
theorem mixed : 2^3 - 2 = 6 := by decide
end PairWindow
