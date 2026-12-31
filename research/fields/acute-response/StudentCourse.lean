namespace StudentCourse

-- a = treated below threshold, b = control at or above.
-- Sum squared distances from 28 and -9 respectively.
-- Any counted exception costs at least 19² in this sum.
theorem post (a b : Nat)
    (budget : 361 * (a+b) + 56 * 926 + 18 * 80 ≤
      28936 + 34 * 784 + 33 * 81) :
    a+b ≤ 13 ∧ 33 * (34-a) ≥ 34 * b + 20 * 34 := by omega

theorem follow (a b : Nat)
    (budget : 361 * (a+b) + 56 * 944 + 18 * 93 ≤
      29055 + 34 * 784 + 33 * 81) :
    a+b ≤ 10 ∧ 33 * (34-a) ≥ 34 * b + 23 * 34 := by omega

-- Recenter the treated changes at 34 and 33, dropping control squares.
theorem both (a b missed : Nat)
    (postCost : 625 * a + 68 * 926 ≤ 28936 + 34 * 1156)
    (followCost : 576 * b + 66 * 944 ≤ 29055 + 34 * 1089)
    (unionBound : missed ≤ a+b) :
    a ≤ 8 ∧ b ≤ 6 ∧ 20 ≤ 34-missed := by omega
end StudentCourse

namespace StudentCourse
-- For offsets u,v from 33, three times the per-person cost is
-- 5u²+(3v-2u)², or the same with u,v reversed.
theorem joint (missed : Nat)
    (cost : 960 * missed + 66 * (926 + 944) + 4 * 80 + 6 * 93 ≤
      28936 + 29055 + 2 * 625 + 2 * 34 * 1089 + 33 * (4 + 9)) :
    25 ≤ 34 - missed := by omega
end StudentCourse
