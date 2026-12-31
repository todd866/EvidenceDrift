import Std
namespace EpScale

-- Unobserved paired differences are -1, 0, or 1.
-- i counts adverse-to-the-contrast +1s in peer, c counts -1s in control.
theorem belowThreshold (i c : Nat) (h : i + c ≤ 28) :
    352 * (26 + i) + 349 * c < 349 * 55 := by omega

theorem reversal : 352 * (26 + 29) > 349 * 55 := by decide

-- The two outcomes have different observed effects on the additive scale.
-- Variances of paired means and plug-in log ratios are proportional
-- to the discordant count minus a fixed constant, or the count itself.
theorem discordance (i c : Nat) (hi : i ≤ 14) (hc : c ≤ 23) :
    26 ≤ 54 - 2*i ∧ 54 - 2*i ≤ 54 ∧
    55 ≤ 101 - 2*c ∧ 101 - 2*c ≤ 101 := by omega
end EpScale
