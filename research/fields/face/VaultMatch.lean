-- With at most one omitted success in a fixed disjoint pairing,
-- the difference in total successes can move by at most one.
theorem one_omission (other target addOther addTarget : Nat)
    (margin : target + 2 ≤ other) (h : addOther + addTarget ≤ 1) :
    target + addTarget < other + addOther := by
  omega

example : (171747250 : Nat) - 44441601 = 127305649 := by decide
