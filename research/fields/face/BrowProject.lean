-- For a fixed set of signed compressions in arbitrary integer units,
-- allowing each spring to release separately cannot lower the summed
-- push relative to clipping the sum once. This holds at fixed motion.
def independentPush : List Int → Int
  | [] => 0
  | x :: xs => max 0 x + independentPush xs

theorem clipSeparately (xs : List Int) :
    max 0 xs.sum ≤ independentPush xs := by
  induction xs with
  | nil => decide
  | cons x xs ih =>
    simp only [List.sum_cons, independentPush]
    omega
