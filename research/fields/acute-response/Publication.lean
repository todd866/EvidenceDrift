import Std
-- The observed contrast difference does not identify a publication effect.
-- Differences between trial contexts can account for any residual gap.
theorem unidentified (gap selection : Int) :
    ∃ context : Int, gap = selection + context :=
  ⟨gap-selection,by omega⟩

-- Decompose the standardized gap when the four rates share weights.
theorem decompose (drugP placeboP drugU placeboU : Int) :
    (drugP-placeboP)-(drugU-placeboU) =
    (drugP-drugU)-(placeboP-placeboU) := by omega
