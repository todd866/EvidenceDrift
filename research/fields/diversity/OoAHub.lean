import Std
namespace OoAHub

-- Dates in years BP. The fitted group mean predates neither edge of the interval.
theorem gap (groupMean event : Int) (oldest : groupMean ≤ 35208)
    (recentEdge : 45000 ≤ event) : 9792 ≤ event - groupMean := by omega

-- For a fixed number of observations, shifting either coordinate by a
-- stratum-specific constant cancels after centring within that stratum.
theorem centered (n x total shift : Int) :
    n * (x + shift) - (total + n * shift) = n*x - total := by
  rw [Int.mul_add]
  omega

-- An unlocated bottleneck only uses the sum of branch-specific drift
-- in a simple two-stage model. Moving some from stage 1 to 2 preserves it.
theorem allocation (first second move : Nat) (h : move ≤ first) :
    (first - move) + (second + move) = first + second := by omega
end OoAHub
