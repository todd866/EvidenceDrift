namespace DiverCounts
-- Everyone in the later band was either counted earlier or absent then.
theorem additions (both absent : Nat) (pool : both ≤ 764)
    (later : both + absent = 1285) : 521 ≤ absent ∧ 40 * 1285 < 100 * absent := by
  omega

theorem younger (both absent : Nat) (pool : both ≤ 3)
    (later : both + absent = 12) : 9 ≤ absent := by
  omega

-- Allow either rounding direction at ties in all three printed percentages.
theorem rounding (a b c : Nat)
    (early : 2000*a ≤ 197*7804)
    (young : 5789 ≤ 2000*b)
    (middle : 441*5789 ≤ 2000*c) :
    512 + a ≤ b+c := by omega
end DiverCounts
