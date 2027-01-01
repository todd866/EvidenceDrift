import Std
namespace MapClock

-- A common positive integer change of length units cancels in
-- each ratio of a tract to a chromosome span, by cross multiplication.
theorem cancelScale (tract span factor : Nat) :
    (tract * factor) * span = tract * (span * factor) := by
  rw [Nat.mul_assoc, Nat.mul_comm factor span]

-- Bounds for the specified simulated batches. No independence assumption.
theorem comparison (swapHits swapTotal longHits longTotal : Nat)
    (a : swapHits ≤ 6) (b : 1347 ≤ swapTotal)
    (c : 997 ≤ longHits) (d : longTotal ≤ 1348) :
    200 * swapHits < swapTotal ∧ 7 * longTotal < 10 * longHits := by omega
end MapClock
