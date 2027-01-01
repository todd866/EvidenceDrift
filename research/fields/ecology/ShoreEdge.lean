-- If each crossing has a witness within w and its distance increases by
-- at most e, the same witnesses work within w+e. Membership is fixed.
theorem crossingSlack (d d' : Nat → Nat → Nat) (w e : Nat)
    (close : ∀ s, ∃ i, d s i ≤ w)
    (err : ∀ s i, d' s i ≤ d s i + e) :
    ∀ s, ∃ i, d' s i ≤ w + e := by
  intro s
  obtain ⟨i,h⟩ := close s
  exact ⟨i, Nat.le_trans (err s i) (Nat.add_le_add_right h e)⟩

-- A shared offset in modern and ancient distances cancels in the increment.
theorem sharedOffset (ancient modern offset : Int) :
    (ancient + offset) - (modern + offset) = ancient - modern := by omega
