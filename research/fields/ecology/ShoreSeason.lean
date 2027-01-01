-- With at most four sampled shells per trip and two reassigned,
-- early autumn trips >= 2 >= early winter trips.
-- At least five winter shells remain in SADBS and two in OBS1.
-- Hence late winter trips >= 3 >= late autumn trips.
-- E and L denote the totals of represented trips in each period.
theorem no_joint_switch (E L ea ew la lw : Nat)
    (early : ew ≤ ea) (late : la ≤ lw) (autumn : ea*L < la*E) :
    ew*L < lw*E :=
  Nat.lt_of_le_of_lt (Nat.mul_le_mul_right L early)
    (Nat.lt_of_lt_of_le autumn (Nat.mul_le_mul_right E late))

example : 2*9 < 3*7 ∧ 2*9 > 2*7 := by decide
