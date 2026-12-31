namespace ScanClaims

-- The clinical window is explicit. A different deterioration window
-- requires a bridge premise before the statements conflict.
def noneStable {P W : Type} (treated : P → Prop) (declined : P → W → Prop)
    (w : W) := ∀ p, ¬ declined p w → ¬ treated p

theorem clash {P W : Type} (treated : P → Prop) (declined : P → W → Prop)
    (u v : W) (same : u = v) (no : noneStable treated declined u)
    (caseReport : ∃ p, ¬ declined p v ∧ treated p) : False := by
  subst v
  obtain ⟨p, stable, surgery⟩ := caseReport
  exact no p stable surgery

-- Both statements can hold if the windows differ.
theorem split :
    ∃ (t : Unit → Prop) (d : Unit → Bool → Prop),
      noneStable t d true ∧ (∃ p, ¬ d p false ∧ t p) := by
  refine ⟨fun _ => True, fun _ w => w = true, ?_, ⟨(), by decide, trivial⟩⟩
  exact fun _ h => False.elim (h rfl)

-- Exactly one event. The smaller of the two possible assignment masses
-- is a lower bound on the two-sided probability-ordered Fisher p-value.
theorem noRejection (a b k : Nat) (ha : a + b < k*a) (hb : a + b < k*b)
    (mass : Nat) (h : mass = a ∨ mass = b) : a + b < k*mass := by
  rcases h with rfl | rfl
  · exact ha
  · exact hb

example (mass : Nat) (h : mass = 34 ∨ mass = 155) :
    34 + 155 < 20 * mass := noRejection 34 155 20 (by decide) (by decide) mass h

end ScanClaims
