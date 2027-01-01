-- Errors in two readings may move in opposite directions.
theorem gapPreserved (brow bar actualBrow actualBar error : Nat)
    (gap : brow + 2 * error < bar)
    (up : actualBrow ≤ brow + error)
    (down : bar ≤ actualBar + error) :
    actualBrow < actualBar := by
  omega

-- A common positive change of scale preserves an ordering.
theorem scalePreserved (brow bar scale : Nat)
    (positive : 0 < scale) (less : brow < bar) :
    scale * brow < scale * bar :=
  Nat.mul_lt_mul_of_pos_left less positive
