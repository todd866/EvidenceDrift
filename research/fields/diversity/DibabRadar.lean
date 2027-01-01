import Std

-- Twice the contrast between two pairs of equally weighted site means.
theorem radar_reference (a b c d k : Int) :
    (a+k)+(b+k)-((c+k)+(d+k)) = a+b-(c+d) := by omega

-- Thousandths of a mm/year. Two discrepancies spanning the reported
-- central 90% cannot both lie within one unit of rate of one offset.
theorem radar_spread (lo hi k : Int) (a : lo ≤ 498) (b : 2625 ≤ hi) :
    lo < k - 1000 ∨ k + 1000 < hi := by omega
