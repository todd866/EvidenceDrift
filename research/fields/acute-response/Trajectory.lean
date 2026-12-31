import Std

namespace Trajectory
-- Change in [-5,5]. Bounds in thousandths. A paired t satisfies
-- mean^2*(n-1) <= t^2*(25-mean^2), since sum of squares <= 25*n.
def conflict (n d t : Nat) : Prop :=
  t*t*(25000000-d*d) < 1000000*d*d*(n-1)
theorem allSix :
    conflict 40 2490 2505 ∧ conflict 116 2040 2045 ∧
    conflict 29 1570 1585 ∧ conflict 36 2380 2385 ∧
    conflict 63 2310 2325 ∧ conflict 138 1980 1975 := by
  unfold conflict
  decide
end Trajectory

namespace Trajectory
-- Units .001. Upper bound 5 for each of 18 absent cases.
theorem remainingDrop (baseline lost final : Nat)
    (h : 40*4795 + 160*3255 ≤ baseline) (l : lost ≤ 18*5000)
    (f : final ≤ 182*2275) : lost + final + 182*1140 ≤ baseline := by omega
end Trajectory
