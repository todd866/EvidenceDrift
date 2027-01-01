-- If a route remains available after losing a stop it never used,
-- closures outside that route cannot raise the required cap.
theorem checkOnlyUsed {Stop : Type} (used : Stop → Prop)
    (cap : Nat) (after : Stop → Nat)
    (survives : ∀ s, ¬ used s → after s ≤ cap)
    (bound : Nat) (base : cap ≤ bound)
    (tested : ∀ s, used s → after s ≤ bound) :
    ∀ s, after s ≤ bound := by
  intro s
  by_cases h : used s
  · exact tested s h
  · exact Nat.le_trans (survives s h) base
