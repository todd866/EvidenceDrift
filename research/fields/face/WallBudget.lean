namespace WallBudget
-- Areas in ten-thousandths of a square millimetre.
theorem shallow : 2400*340 - (2400*320 + 32*(1340-320)) = 15360 := by decide
theorem deep : 2400*340 - (2400*250 + 70*(2340-250)) = 69700 := by decide
-- Over a 10 mm breadth, at 1.90 g/cm^3, saving in micrograms
-- equals area difference in these units times 19/10.
theorem scale (area : Nat) (h : area ≤ 69700) :
    area*19 < 133000*10 := by omega
-- At equal stored energy, a 1.5 load cap requires compliance
-- of at least four ninths of reference, in common positive units.
theorem forceCap (c reference : Nat) :
    4 * reference ≤ 9 * c ↔ 4 * (reference - c) ≤ 5 * c := by omega
end WallBudget
