import Std
namespace DepressionSources

-- Row 85. At EUR 40k/QALY a gain of 1/10000 QALY is worth 40 tenths.
theorem signMatters (gain : Int) (lo : 50 ≤ gain) (hi : gain ≤ 150) :
    40*gain - 12814 < 0 ∧ 40*gain + 12814 > 0 ∧
    40*gain + 19126 > 0 := by omega

-- Joling Table 4. Even allowing rounding, 0.04 QALYs at the
-- printed ratio requires costs well above EUR 4149.
theorem dyad : 35 * (2*157534-1) > (2*4149+1)*1000 := by decide

-- Sado original and review, tested explicitly as yen per QALY.
theorem japan (k : Nat) (h : 913700 < k) :
    268550 < k ∧ 537100 < k ∧ 342638 < k ∧ 913700 < k := by omega
end DepressionSources
