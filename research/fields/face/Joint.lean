import Std
namespace Joint

-- Reduction in the sum of compressions, in fixed point units.
-- Compare two allocations on equally sized rising and descending grids.
theorem tilt (rising falling lowerEdge upperEdge : Nat)
    (wins : falling * upperEdge < rising * lowerEdge) :
    (rising + falling) * upperEdge < rising * (lowerEdge + upperEdge) := by
  rw [Nat.add_mul, Nat.mul_add, Nat.add_comm (rising * lowerEdge)]
  exact Nat.add_lt_add_left wins _

-- The number with any benefit and the number crossing a larger
-- benefit threshold can rank two geometries in opposite orders.
theorem trade (splitSmall splitBig upperSmall upperBig : Nat)
    (coverage : upperSmall + upperBig < splitSmall + splitBig)
    (large : splitBig < upperBig) :
    upperSmall + (upperBig - splitBig) < splitSmall := by omega
end Joint
