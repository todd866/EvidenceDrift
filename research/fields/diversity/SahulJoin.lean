-- An itinerary requires one witness for both constraints.
theorem separate_of_joined {α : Type} (a b : α → Prop)
    (h : ∃ x, a x ∧ b x) : (∃ x, a x) ∧ (∃ x, b x) := by
  obtain ⟨x, ha, hb⟩ := h
  exact ⟨⟨x,ha⟩,⟨x,hb⟩⟩

-- The two counts alone allow every shared count from 0 to 114.
-- Counts by category are incoming only, outgoing only, both, neither.
theorem overlap_range (both : Nat) :
    (∃ a b n : Nat, a + both = 347 ∧ b + both = 114 ∧
                   a + b + both + n = 1468) ↔ both ≤ 114 := by
  constructor
  · rintro ⟨a,b,n,ha,hb,hn⟩
    omega
  · intro h
    exact ⟨347-both,114-both,1007+both,by omega,by omega,by omega⟩
