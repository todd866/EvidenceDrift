import Std
namespace Density

-- Weights in half-person units. r represents hundredths of the rate
-- elsewhere. Compare contributions to a hypothetical common pool.
theorem crossing (r : Nat) :
    285909*r > (1151145-285909)*100 ↔ r ≥ 303 := by omega

theorem specialistShare : 285909*100 > (285909+175436)*61 ∧
    285909*100 < (285909+175436)*62 := by decide

theorem densityRatio :
    413645*10499040*100 > 737500*2406274*244 ∧
    413645*10499040*100 < 737500*2406274*245 := by decide
end Density

namespace Density
-- One rich patch against 499 equal-area background patches.
theorem quarter (rich sparse : Nat) :
    4*rich ≥ rich + 499*sparse ↔ 3*rich ≥ 499*sparse := by omega
end Density
