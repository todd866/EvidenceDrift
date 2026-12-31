namespace DBTLineage

-- Euler Table III, model B. Limits are hundredths of the interaction IRR.
inductive Level where | major | minor
def lower : Level → Nat | .major => 106 | .minor => 85
def upper : Level → Nat | .major => 121 | .minor => 97
def coarse (_ : Level) := true

-- Even taking any value inside each printed interval, the broad label
-- cannot reconstruct which side of one the fitted interaction occupies.
theorem lostDirection (v : Level → Nat)
    (bounds : ∀ i, lower i ≤ v i ∧ v i ≤ upper i) :
    ¬ ∃ f : Bool → Prop, ∀ i, f (coarse i) ↔ 100 < v i := by
  rintro ⟨f,h⟩
  have a := (bounds .major).1
  have b := (bounds .minor).2
  change 106 ≤ v .major at a
  change v .minor ≤ 97 at b
  have p : f true := (h .major).mpr (by omega)
  have q : 100 < v .minor := (h .minor).mp p
  omega

-- A later observation is usable at intake only if it has already occurred.
theorem later (session : Nat) (h : 6 ≤ session) : ¬ session ≤ 0 := by omega
end DBTLineage
