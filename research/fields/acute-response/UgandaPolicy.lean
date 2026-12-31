namespace UgandaPolicy

-- Hypothetical improvements in hundredths of a PHQ-9 point relative
-- to eight mixed sessions. The six-session mixed arm was never assigned.
theorem opposite (observed : Int) (positive : observed > 0) :
    ∃ shorteningA focusA shorteningB focusB : Int,
      shorteningA + focusA = observed ∧ shorteningB + focusB = observed ∧
      shorteningA > 0 ∧ shorteningB < 0 ∧ focusA ≥ 0 ∧ focusB ≥ 0 := by
  exact ⟨observed, 0, -observed, 2 * observed, by omega⟩

-- Means rounded to one decimal in tenths, scaled here to hundredths.
theorem differentQuantities (six eight : Int)
    (a : 435 ≤ six ∧ six ≤ 445) (b : 525 ≤ eight ∧ eight ≤ 535) :
    80 ≤ eight - six ∧ eight - six ≤ 100 ∧ eight - six < 198 := by
  omega
end UgandaPolicy
