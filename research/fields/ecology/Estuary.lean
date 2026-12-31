import Std
namespace Estuary

-- Shell masses in centigrams, bounded by the two printed alternatives.
-- Lower mass per large piece is below 190, upper above 640.
theorem shell (upper lower u l : Nat)
    (hu : (u = 284 ∧ 190000 ≤ upper) ∨ (u = 156 ∧ 99994 ≤ upper))
    (hl : (l = 317 ∧ lower ≤ 60000) ∨ (l = 199 ∧ lower ≤ 37000)) :
    upper * l > 3 * lower * u := by
  rcases hu with ⟨rfl,h⟩ | ⟨rfl,h⟩ <;>
    rcases hl with ⟨rfl,k⟩ | ⟨rfl,k⟩ <;> omega

-- V is the matching Blombos excavation volume in whole litres.
theorem crossover (V : Nat) :
    10*440*V > 3404*315 ↔ 244 ≤ V := by omega

-- Common positive denominator cancelled. Counts use Table 6.
theorem small :
    100*(3960*315 - 1114*358 : Nat) >
    99*(4476*315 - 1554*358 : Nat) := by decide
end Estuary
