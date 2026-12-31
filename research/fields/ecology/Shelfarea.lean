import Std
namespace Shelfarea
-- Inputs are retained fractions represented with a common denominator.
-- First kilometre retains 21–22%, outer ring 93–94%.
theorem land (inner outer den : Nat) (positive : 0 < den)
    (lo : 21*den ≤ 100*inner) (hi : 100*inner ≤ 22*den)
    (o : 93*den ≤ 100*outer) (p : 100*outer ≤ 94*den) :
    4*inner < outer ∧ 2*outer < 9*inner := by omega
end Shelfarea
