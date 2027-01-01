import Std

namespace TrialOverlap

/-- A counts a subset, B its disjoint complement, U the whole.
Summing the subset and the whole overstates the count by precisely A. -/
theorem excess (a b u : Nat) (partition : u = a + b) :
    a + u - (a + b) = a := by omega

/-- Even distinct labels and correct marginal counts cannot make the
two rows disjoint subsets of a common universe of this size. -/
theorem cannotFit (a b u : Nat) (partition : u = a + b) (positive : 0 < a) :
    ¬ a + u ≤ a + b := by omega

theorem posttest : (96 + 141) + (238 + 321) - ((96 + 141) + (142 + 180)) = 237 :=
  excess (96 + 141) (142 + 180) (238 + 321) rfl

theorem baseline : (331 + 349) + (614 + 635) - ((331 + 349) + (283 + 286)) = 680 :=
  excess (331 + 349) (283 + 286) (614 + 635) rfl

end TrialOverlap
