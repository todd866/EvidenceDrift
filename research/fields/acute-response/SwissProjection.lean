import Std

namespace SwissProjection

-- Units of 0.001. Eliminate admission A from K = I - W.
-- For H and j, let a = W_HA, b = W_Aj and x = W_Hj, all scaled.
-- The squared re-normalised edge is (1000*x + a*b)^2 /
-- ((10^6-a^2)*(10^6-b^2)). The first denominator is common.
def wins (a x b y c : Int) : Prop :=
  (1000*x+a*b)^2 * (1000000-c^2) >
  (1000*y+a*c)^2 * (1000000-b^2)

theorem before : (235 : Int)^2 > (-190 : Int)^2 := by decide
theorem after : wins 191 (-190) (-240) 235 0 := by
  unfold wins
  decide

-- Even the adverse rounding endpoints preserve this pairwise comparison.
-- Units below are half-thousandths, with a zero absent A-separation edge.
theorem endpoints :
    (2000 * 379 + 381 * 479 : Int)^2 * 4000000 >
    (2000 * 471 : Int)^2 * (4000000 - 479^2) := by decide

end SwissProjection
