namespace DutchCourse
inductive Care where
  | medication | psychotherapy | combined | discretionary
  deriving DecidableEq
open Care
abbrev Course := Care × Care

def comparators : List Course :=
  [(psychotherapy, discretionary), (psychotherapy, psychotherapy),
   (medication, discretionary), (medication, medication)]

theorem absent : (medication, psychotherapy) ∉ comparators := by decide

-- Knowing both continuous courses have more dropout than the intervention
-- places no constraint on the sequential course without a bridge assumption.
theorem unconstrained (intervention meds therapy : Nat)
    (h : 0 < intervention) (hm : intervention < meds)
    (ht : intervention < therapy) :
    ∃ low high : Nat, low < intervention ∧ intervention < high ∧
      high ≤ meds ∧ high ≤ therapy := by
  exact ⟨0, intervention + 1, h, by omega, hm, ht⟩
end DutchCourse
