namespace LinkRole

structure Window where
  lo : Nat
  hi : Nat
  valid : lo ≤ hi

def Window.contains (w : Window) (d : Nat) := w.lo ≤ d ∧ d ≤ w.hi

-- Necessary for reporting outcomes observed at or after trial start.
def feasible (s p : Window) : Prop :=
  ∃ a b, s.contains a ∧ p.contains b ∧ a ≤ b

theorem impossible_iff (s p : Window) : ¬ feasible s p ↔ p.hi < s.lo := by
  constructor
  · intro h
    apply Nat.lt_of_not_ge
    intro hle
    exact h ⟨s.lo,p.hi,⟨Nat.le_refl _,s.valid⟩,⟨p.valid,Nat.le_refl _⟩,hle⟩
  · rintro h ⟨a,b,⟨ha,_⟩,⟨_,hb⟩,hab⟩
    omega

-- For a protocol the same chronology is compatible with prospective posting.
theorem prior_protocol (s p : Window) (h : ¬ feasible s p) :
    ∀ a b, s.contains a → p.contains b → b < a := by
  have e := (impossible_iff s p).mp h
  rintro a b ⟨ha,_⟩ ⟨_,hb⟩
  omega
end LinkRole
