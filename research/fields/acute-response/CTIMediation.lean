import Std
namespace CTIMediation

-- Absolute logit coefficient magnitudes in thousandths. Allow either tie.
theorem fraction (total direct : Nat)
    (tl : 1235 ≤ total) (th : total ≤ 1245)
    (dl : 635 ≤ direct) (dh : direct ≤ 645) :
    100*(total-direct) < 50*total ∧ 100*direct > 50*total := by omega

-- Synthetic examples. Cells are high rating with/without a return, then low
-- rating with/without a return. All quantities are masses out of 100.
structure Joint where
  highReturn : Nat
  highNo : Nat
  lowReturn : Nat
  lowNo : Nat
  deriving DecidableEq

def early (high : Nat) : Joint :=
  ⟨high/10, high-high/10, (100-high)*4/10, (100-high)*6/10⟩

def late (returns highAmongReturns highAmongOthers : Nat) : Joint :=
  ⟨highAmongReturns, highAmongOthers, returns-highAmongReturns,
   100-returns-highAmongOthers⟩

-- Forward: treatment changes only the high-rating rate, with fixed return
-- risks 10% and 40%. Reverse: treatment fixes the return rate first.
theorem collision :
    early 40 = late 28 4 36 ∧ early 70 = late 19 7 63 := by decide

def nReturn (j : Joint) := j.highReturn+j.lowReturn
-- Setting the high state for everyone changes return risk under the first
-- model. Reassigning all later reports cannot change an earlier event.
theorem intervene :
    nReturn (early 100) = 10 ∧ nReturn (early 0) = 40 ∧
    nReturn (late 28 28 72) = nReturn (late 28 0 0) ∧
    nReturn (late 19 19 81) = nReturn (late 19 0 0) := by decide
end CTIMediation
