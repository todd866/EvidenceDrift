-- A total equal to two initially equal sides less a one-side cut.
-- Quantities are in hundredths of the original one-side force.
theorem oneSideCut (side cut total : Nat) (positive : 0 < side)
    (account : total + side * cut = side * 200)
    (atMost85 : total ≤ side * 170) : 30 ≤ cut := by
  apply Classical.byContradiction
  intro h
  have sm : side * cut < side * 30 :=
    Nat.mul_lt_mul_of_pos_left (by omega) positive
  omega
