import Std
-- S7 broad dose estimates in millionths of a standard deviation.
-- Any nonnegative weighted average of the two point estimates falls short.
theorem pooling_insufficient (a b : Nat) (positive : 0 < a+b) :
    a*113671+b*90514 < (a+b)*353235 := by omega

-- A trial ID may survive while the investigational comparison is absent.
inductive Arm where | target | comparator | placebo deriving DecidableEq
def retained : List Arm := [.comparator, .placebo]
example : Arm.placebo ∈ retained ∧ Arm.comparator ∈ retained ∧
    Arm.target ∉ retained := by decide
