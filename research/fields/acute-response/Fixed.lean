import Std
namespace Fixed

-- Two remission labels, equal loss per disagreement. Every input is a count.
def consistent (n k p : Nat) : Prop :=
  (2*p-1)*n ≤ 200*k ∧ 200*k ≤ (2*p+1)*n

-- A small net difference cancels errors in opposite directions.
theorem cancellation (symOnly funOnly : Nat) :
    symOnly + funOnly = (symOnly - funOnly) + (funOnly - symOnly)
      + 2 * min symOnly funOnly := by omega

-- Bounds do not depend on assuming the nominal sample is the exact denominator.
theorem depression (n s f j : Nat) (hn : 0 < n)
    (a : consistent n s 38) (b : consistent n f 32) (c : consistent n j 23) :
    f < s ∧ 22*n + 200*j ≤ 100*(s+f) ∧ 100*(s+f) ≤ 26*n + 200*j := by
  unfold consistent at *
  omega

theorem anxiety (n s f j : Nat) (hn : 0 < n)
    (a : consistent n s 30) (b : consistent n f 45) (c : consistent n j 25) :
    s < f ∧ 23*n + 200*j ≤ 100*(s+f) ∧ 100*(s+f) ≤ 27*n + 200*j := by
  unfold consistent at *
  omega
end Fixed

namespace Fixed
-- If work is unrecorded, averaging social and home gives a global
-- score of 3*(social+home)/2. Compare to six without rounding.
theorem missingWork (social home : Nat) (h : social + home ≤ 4) :
    3*(social+home) ≤ 2*6 ∧
    0 + social + home ≤ 6 ∧ 6 < 10 + social + home := by omega
end Fixed
