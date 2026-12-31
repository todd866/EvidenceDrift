namespace RaterAlias

-- If source type is fixed by instrument label, any additive source
-- coefficient can be reabsorbed in the unrestricted instrument effects.
-- Use integer units at any fixed precision.
theorem aliasing {I T : Type} (clinician : I → Bool) (trial : T → Int)
    (instrument : I → Int) (beta alternative : Int) :
    ∃ replacement : I → Int, ∀ (t : T) (i : I),
      trial t + instrument i + (if clinician i then beta else 0) =
      trial t + replacement i + (if clinician i then alternative else 0) := by
  refine ⟨fun i => instrument i + (if clinician i then beta - alternative else 0), ?_⟩
  intro t i
  cases h : clinician i <;> simp [h] <;> omega
end RaterAlias
