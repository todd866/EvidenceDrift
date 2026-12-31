import Std
namespace LidzPressure

-- Conditional on a common case summary and whole-percent rounding.
theorem cap (middle yes : Nat) (rounded : 129*171 ≤ 200*middle)
    (disjoint : middle + yes ≤ 171) : yes ≤ 60 := by omega

theorem minimumChanges (middle retained promoted : Nat)
    (rounded : 129*171 ≤ 200*middle) (disjoint : middle + retained ≤ 171)
    (later : retained + promoted = 96) : 36 ≤ promoted := by omega

theorem noDenominator (n : Nat) (size : n ≤ 171)
    (reported : 2000*106 < 1233*n) : False := by omega
end LidzPressure
