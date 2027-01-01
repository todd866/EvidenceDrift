import Std
namespace QafzehBrow
-- Scores in tenths. Compare seven earlier sites to eleven later sites.
-- Only the extremes of the four pairs matter for this bound.
theorem site_gap (s q m a : Nat) (hs : 1649 ≤ s) (hq : 832 ≤ q)
    (hm : m ≤ 1628) (ha : a ≤ 966) :
    7 * (8498 + m + a) + 410 * 7 * 11 < 11 * (7451 + s + q) := by omega

theorem local_sign :
    (832 : Nat) < 1008 ∧ 1008 < 1622 ∧ 2 * 1008 < 832 + 1649 := by decide
end QafzehBrow
