namespace Coordination

-- A single retained code cannot separate the two paths.
structure Incident where
  crash : Bool
  caution : Bool

def firstCode (p : Incident) : Nat :=
  if p.crash then 20 else if p.caution then 25 else 0

def eligible (p : Incident) := p.crash && p.caution

theorem lost_interaction : ¬ ∃ f : Nat → Bool, ∀ p, f (firstCode p) = eligible p := by
  rintro ⟨f,h⟩
  have a := h ⟨true,true⟩
  have b := h ⟨true,false⟩
  simp [firstCode,eligible] at a b
  simp [a] at b

-- Eleven severe code-20 cases. Five older, six undertriaged.
-- Let x be both older and undertriaged. Every x from zero to five works.
theorem compatible (x : Nat) :
    (∃ y z w : Nat, x+y=5 ∧ z+w=6 ∧ x+z=6 ∧ y+w=5) ↔ x ≤ 5 := by
  constructor
  · rintro ⟨y,z,w,h,_⟩
    omega
  · intro h
    exact ⟨5-x,6-x,x,by omega⟩

-- Under deletion only, the largest simulation has at most 600 utterances.
-- A reversal needs 89/minReal > 133/maxSim.
theorem deletion_required (minReal maxSim : Nat) (cap : maxSim ≤ 600)
    (rev : 89 * maxSim > 133 * minReal) : minReal + 86 ≤ 487 := by omega

theorem alert_collision (severe nonsevere : Nat) (n : severe + nonsevere = 205)
    (s : severe = 116) (over : nonsevere ≥ 102) : False := by omega
end Coordination
