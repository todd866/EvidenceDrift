namespace AaSource
-- Scale isotope differences by ten, then multiply by the total
-- number of protein units. Add 8 to remove the plant intercept.
-- For 970 units the three printed differences give exact witnesses.
def Fits (d meat water : Nat) : Prop :=
  meat + water ≤ 970 ∧ 76 * meat + 194 * water = (d + 8) * 970

theorem coexist :
    Fits 38 194 154 ∧ Fits 33 194 129 ∧ Fits 31 194 119 ∧
    10 * 119 > 970 ∧ 5 * 194 = 970 := by
  unfold Fits
  decide

-- Conservative across rounded Glu-Phe differences ≤ 3.9 per mille
-- and mixtures of both aquatic endpoint types.
theorem ceiling (meat low high total : Nat)
    (eq : 76 * meat + 194 * low + 270 * high ≤ 47 * total)
    (floor : 37 * total ≤ 100 * meat) :
    10 * (low + high) ≤ total := by omega
end AaSource
