namespace Fresh

-- n singleton deliveries, t twin deliveries, e affected infants,
-- a mothers with at least one affected infant.
def possible (n t e a : Nat) : Prop :=
  ∃ s one two : Nat, s ≤ n ∧ one+two ≤ t ∧
    s+one+2*two = e ∧ s+one+two = a

theorem sharp (n t e a : Nat) :
    possible n t e a ↔ max ((e+1)/2) (e-t) ≤ a ∧ a ≤ min e (n+t) := by
  constructor
  · rintro ⟨s,one,two,h₁,h₂,h₃,h₄⟩
    omega
  · intro h
    exact ⟨a-t, a-(a-t)-(e-a), e-a, by omega⟩

-- m additional infants lack size data. Any number of them could qualify.
theorem incomplete (n t e m a : Nat) (_capacity : e+m ≤ n+2*t) :
    (∃ k : Nat, k ≤ m ∧ possible n t (e+k) a) ↔
      max ((e+1)/2) (e-t) ≤ a ∧ a ≤ min (e+m) (n+t) := by
  constructor
  · rintro ⟨k,hk,h⟩
    rw [sharp] at h
    omega
  · intro h
    refine ⟨a-e, by omega, ?_⟩
    rw [sharp]
    omega

end Fresh
