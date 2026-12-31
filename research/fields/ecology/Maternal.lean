import Std
namespace Maternal
theorem count (n : Nat) (allRows : n + 2 + 1 + 2 = 28) : n = 23 ∧ n ≠ 25 := by omega

-- Earliest and latest points on the published calibrated intervals.
theorem gap (a b c d : Int) (ha : a ≤ 3326) (hb : 3648 ≤ b)
    (hc : c ≤ 5600) (hd : 6280 ≤ d) :
    322 ≤ b - a ∧ 680 ≤ d - c := by omega

-- Distances rounded to thousandths. Both directions persist under rounding.
theorem reversal (a b c d : Nat)
    (ha : a ≤ 1251) (hb : 2913 ≤ b) (hc : 5861 ≤ c) (hd : d ≤ 5410) :
    a < b ∧ d < c := by omega
end Maternal
