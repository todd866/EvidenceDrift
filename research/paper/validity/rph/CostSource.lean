namespace CostSource

-- Exact inconsistency even for arbitrary real-valued weights represented
-- here by nonnegative integer counts / a common denominator.
theorem impossible_average (a b c d : Nat) (h : 0 < a+b+c+d) :
    a*95590 + b*135026 + c*144184 + d*103521 <
      (a+b+c+d)*382731 := by omega

theorem three_terms : 135026 + 144184 + 103521 = 382731 := by decide

-- Even a one-rupee tolerance on every published mean, including the total,
-- cannot reconcile the largest of the two printed SC/ST means.
theorem incompatible_total :
    40*(95590+1) + 78*(135026+1) + 315*(144184+1) + 56*(103521+1)
      < 489*(144393-1) := by decide

-- Under the reported 2015 bands, 238000 is feasible but requires a high
-- average in the lowest band even when every other value is at its maximum.
theorem bottom_band (a b c d : Nat) (hb : b ≤ 21*400000)
    (hc : c ≤ 4*600000) (hd : d ≤ 800000)
    (h : a+b+c+d = 100*238000) : 12200000 ≤ a := by omega

end CostSource
