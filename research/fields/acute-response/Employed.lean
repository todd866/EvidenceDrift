import Std

-- Both tests must clear 0.05 in the population to which the claim applies.
-- Inputs are reported p-values in thousandths, columns are paired methods.
def passes (symptom disability : Nat) : Bool := decide (symptom < 50 ∧ disability < 50)

theorem fullGroup : [passes 2 67, passes 6 60, passes 5 61] = [false,false,false] := by decide
theorem higherBaseline : [passes 2 17, passes 19 29, passes 10 19] = [true,true,true] := by decide

-- Separate marginals do not identify the number simultaneously improved.
-- The four cells are both, symptoms only, function only, neither.
def margins (a b c d : Nat) := (a+b+c+d, a+b, a+c)
theorem sameMargins (a b c d : Nat) :
    margins a (b+1) (c+1) d = margins (a+1) b c (d+1) ∧ a ≠ a+1 := by
  unfold margins
  simp only [Prod.mk.injEq]
  omega
