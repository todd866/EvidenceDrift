import Std
namespace HccStage

-- y is the number node positive, a the number stage III or IV.
-- Each subtraction is truncated at zero.
theorem refinement (y₁ a₁ y₂ a₂ : Nat) :
    (y₁ + y₂) - (a₁ + a₂) ≤ (y₁ - a₁) + (y₂ - a₂) := by omega

-- The exact gap is the smaller of summed excess and unused capacity.
theorem cancellation (y₁ a₁ y₂ a₂ : Nat) :
    (y₁ - a₁) + (y₂ - a₂) - ((y₁ + y₂) - (a₁ + a₂)) =
    min ((y₁ - a₁) + (y₂ - a₂)) ((a₁ - y₁) + (a₂ - y₂)) := by omega

-- In one stratum there can be no more late positives than late cases.
-- Equality is attainable by filling late positions first.
theorem leastEarly (total y a : Nat) (hy : y ≤ total) (ha : a ≤ total) :
    (∀ early late : Nat, y = early + late → late ≤ a → y - a ≤ early) ∧
    (∃ early late : Nat, y = early + late ∧ late ≤ a ∧ early ≤ total - a ∧ early = y - a) := by
  constructor
  · intro early late h hl
    omega
  · exact ⟨y-a, min y a, by omega⟩

example : (13:Nat) - 18 = 0 ∧ (8:Nat) - 4 + (5 - 14) = 4 := by decide
end HccStage
