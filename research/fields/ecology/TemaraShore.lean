-- If two snapshots cannot share a reachable cell, no single location
-- can serve all snapshots even when each has a reachable site.
theorem distinctSites {Time Site : Type} (ok : Time → Site → Prop)
    (a b : Time) (disjoint : ∀ s, ok a s → ¬ ok b s) :
    ¬ ∃ s, ∀ t, ok t s := by
  rintro ⟨s,h⟩
  exact disjoint s (h a) (h b)
