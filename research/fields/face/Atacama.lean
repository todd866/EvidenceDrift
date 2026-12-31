import Std
namespace Atacama
-- At the early mix (13 Playa Miller, 84 elsewhere), the late
-- expected count is 13*5/70 + 84*q. Compare with 22, q=k/n.
theorem crossing (k n : Nat) :
    13 * 5 * n + 84 * 70 * k < 22 * 70 * n ↔ 1176*k < 295*n := by
  omega

-- All early male records, including missing skulls as negatives.
-- Give every recorded late male cranial injury healed status.
theorem male_sample (early late : Nat) (he : 16 ≤ early) (hl : late ≤ 6) :
    late * 73 < early * 43 := by omega

-- A change in the unsampled stratum alone can reverse the contrast.
example : 1176 * 1 < 295 * 4 ∧ 1176 * 3 > 295 * 10 := by decide
end Atacama
