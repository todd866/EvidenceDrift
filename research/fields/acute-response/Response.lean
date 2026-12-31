import Std
def sizes : List Nat := [270,36,132,299,133,22,275,254,197,346,250,412]
example : sizes.sum = 2626 := by decide
example : sizes.sum - 36 = 2590 := by decide
-- Every observation falls into high or unclear risk strata.
inductive Risk where | high | unclear | low
def observed (f g : Risk → Int) := f .high = g .high ∧ f .unclear = g .unclear
theorem missing_stratum (f : Risk → Int) (v : Int) :
    ∃ g, observed f g ∧ g .low = v :=
  ⟨fun r => match r with | .low => v | _ => f r, ⟨rfl,rfl⟩,rfl⟩
