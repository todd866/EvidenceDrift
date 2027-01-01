-- Each partition needs a retained meeting cell. Enlarging the eligible
-- set keeps each witness when the reachability relation is unchanged.
theorem relaxExposure (meets : Nat → Nat → Prop) (strict loose : Nat → Prop)
    (includeCell : ∀ i, strict i → loose i)
    (h : ∀ s, ∃ i, meets s i ∧ strict i) :
    ∀ s, ∃ i, meets s i ∧ loose i := by
  intro s
  obtain ⟨i,hm,hi⟩ := h s
  exact ⟨i,hm,includeCell i hi⟩

theorem exposureOrder (wet size : Nat) (positive : 0 < size) :
    (wet = 0 → 2 * wet < size) ∧ (2 * wet < size → wet < size) := by omega
