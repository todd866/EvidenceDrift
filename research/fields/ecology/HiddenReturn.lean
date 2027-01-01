-- Any single predicted hidden count at the shared Wainwright summary.
theorem worstCase (estimate : Nat) :
    65 ≤ estimate - 32 ∨ 65 ≤ 162 - estimate := by omega

-- Even the minimax midpoint cannot cut the larger error below 20 percentage points.
theorem fractionGap : 5 * 65 > 359 - 49 := by decide

-- Deleting layers can hide a direction but cannot create a two-way pair.
theorem noInventedReturn (f g : Nat → Prop) (keep : Nat → Prop)
    (outgoing : ∃ i, keep i ∧ f i) (incoming : ∃ j, keep j ∧ g j) :
    (∃ i, f i) ∧ (∃ j, g j) := by
  obtain ⟨i, _, hi⟩ := outgoing
  obtain ⟨j, _, hj⟩ := incoming
  exact ⟨⟨i, hi⟩, ⟨j, hj⟩⟩
