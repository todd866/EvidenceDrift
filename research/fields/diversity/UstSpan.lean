import Std
-- a and b are the positive distances of two weighted scores from zero.
-- Balancing them cancels the segment moment exactly, before normalization.
theorem balanced_segment (a b : Int) :
    b * (-a) + a * b = 0 := by
  rw [Int.mul_neg, Int.mul_comm b a]
  omega

-- Excess length beyond a cutoff gives the same available pair span
-- at every separation at or above that cutoff, in integer map units.
theorem cutoff_span (length cutoff distance : Nat) (h : cutoff ≤ distance) :
    length - cutoff - (distance - cutoff) = length - distance := by
  omega
