import Std
-- No single nonnegative multiplier of the younger-minus-older vector
-- can generate a strictly negative shift on a positive coordinate.
theorem incompatible (young shift num den : Int)
    (hy : 0 < young) (hs : shift < 0) (hn : 0 ≤ num) (hd : 0 < den) :
    den * shift ≠ num * young := by
  have neg := Int.mul_neg_of_pos_of_neg hd hs
  have pos := Int.mul_nonneg hn (Int.le_of_lt hy)
  omega
