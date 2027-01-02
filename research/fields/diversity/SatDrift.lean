import Std

-- Product of thousandths (Z) and millionths (SD) is in billionths.
-- Pixel position = 57 + (value - .20) * 6025/2 in the panel crop.
-- Locations and half widths are in quarter pixels.
def agrees (z sd x w : Int) : Prop :=
  let center := 57 * 2000000000 + (z*sd - 200000000) * 6025
  let width := sd * 1000 * 6025
  (center - x * 500000000).natAbs < 1000000000 ∧
  (width - w * 500000000).natAbs < 1000000000

theorem fourMatches :
    agrees 20220 11075 518 133 ∧ agrees 19658 11222 476 135 ∧
    agrees 18207 12216 498 146 ∧ agrees 18665 13301 810 160 := by
  unfold agrees
  decide

-- Per-site identity with a common reference. Aggregating requires matched weights.
theorem matched (a b c d : Int) :
    (c-d)*(a-d) - (c-d)*(b-d) = (a-b)*(c-d) := by
  rw [← Int.mul_sub, Int.mul_comm]
  congr 1
  omega
