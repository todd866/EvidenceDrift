import Std

namespace PsiDesign

-- A row can include any visit, and the row-specific term can vary freely.
-- If scale is a function of trial, any replacement scale effects fit
-- exactly as well after a change of unrestricted trial intercepts.
theorem replaceScale {Row Trial Scale : Type}
    (trial : Row → Trial) (instrument : Trial → Scale)
    (visit : Row → Rat) (base : Trial → Rat) (old new : Scale → Rat) :
    ∃ adjusted : Trial → Rat, ∀ r : Row,
      adjusted (trial r) + new (instrument (trial r)) + visit r =
      base (trial r) + old (instrument (trial r)) + visit r := by
  refine ⟨fun t => base t + old (instrument t) - new (instrument t), ?_⟩
  intro r
  simp [Rat.sub_add_cancel]

#print axioms replaceScale

end PsiDesign
