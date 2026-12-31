import Std
namespace Value
-- w is the fraction of the reported productivity offset credited,
-- in basis points. Assume unchanged positive incremental QALYs.
def passes (w ceiling : Nat) :=
  112081 * 10000 ≤ ceiling * 10000 + 62735 * w

theorem at100 (w : Nat) : passes w 100000 ↔ 1926 ≤ w := by
  unfold passes
  omega

theorem at50 (w : Nat) : passes w 50000 ↔ 9896 ≤ w := by
  unfold passes
  omega

-- Scale fixed cost per person inversely with volume. v is percentage of
-- original volume. Calibrated at v=100 and v=50; no scale effect on outcomes.
def scalePasses (v : Nat) := 60743 * 100 ≤ 111397 * v
theorem volume (v : Nat) : scalePasses v ↔ 55 ≤ v := by
  unfold scalePasses
  omega
end Value
