import Std
namespace StemDecode

-- Counts among 2048 simulated windows. Cross multiply to compare
-- with the lower-score band of the original 224 plotted MSL markers.
theorem frequency (few many : Nat) (a : few ≤ 41) (b : 345 ≤ many) :
    8*few < many ∧ 8*few*224 < 43*2048 := by omega

-- Means rounded conservatively to thousandths. At this date two score
-- bands can have much closer mean simulated stem shares than scores.
theorem contrast (sLow sHigh pLow pHigh : Int)
    (a : sLow ≤ 523) (b : 972 ≤ sHigh)
    (c : pLow ≥ 450) (d : pHigh ≤ 523) :
    6*(pHigh-pLow) < sHigh-sLow := by omega
end StemDecode
