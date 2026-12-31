namespace JointCounts

-- Each affected woman contributes one or two events in this family.
structure Profile where
  once : Nat
  twice : Nat

def events (p : Profile) := p.once + 2*p.twice
def affected (p : Profile) := p.once + p.twice

def belowHalf (a b : Profile) : Prop := 2*affected a*266 < affected b*253

-- The map from the same pair of event totals to a threshold decision
-- cannot be correct in both worlds. Statistical fits are separate tests.
theorem noClassifier (rule : Nat → Nat → Prop)
    (h : ∀ a b : Profile, events a = 24 → events b = 56 →
      (rule (events a) (events b) ↔ belowHalf a b)) : False := by
  have x := h ⟨22,1⟩ ⟨50,3⟩ rfl rfl
  have y := h ⟨24,0⟩ ⟨32,12⟩ rfl rfl
  simp [events, belowHalf, affected] at x y
  exact y x
end JointCounts
