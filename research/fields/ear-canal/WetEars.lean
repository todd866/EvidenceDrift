import Std
namespace WetEars

-- Any mix of the two published Enseada mean shares, in percentage units.
theorem mixture (a b : Nat) :
    63*(a+b) + 5*(a+b) ≤ 77*a + 68*b := by omega

-- Under a stylised equal-consumption accounting, supplying 68% of
-- 100 rations with 10 workers requires more per worker than 63% with 30.
theorem output : 3 * (63 : Nat) * 10 < 68 * 30 := by decide

-- A common probability of recording a marker, conditional on doing the
-- work, plus equal exposure outside the work, preserves workforce ordering.
theorem order (workers gap excess base : Nat) :
    base + workers * excess ≤ base + (workers + gap) * excess := by
  rw [Nat.add_mul]
  omega
end WetEars
