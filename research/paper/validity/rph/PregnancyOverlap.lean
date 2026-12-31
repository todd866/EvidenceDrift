namespace PregnancyOverlap

-- p pregnant, e losses, w pregnant under both strategies.
-- i losses inside the common stratum, u outside it.
def possible (p e w i : Nat) : Prop :=
  ∃ u, i ≤ w ∧ e = i + u ∧ u + w ≤ p

theorem sharp (p e w i : Nat) (h : w ≤ p) :
    possible p e w i ↔ e-(p-w) ≤ i ∧ i ≤ min e w := by
  constructor
  · rintro ⟨u,h₁,h₂,h₃⟩
    omega
  · intro b
    exact ⟨e-i,by omega⟩

-- n total mass, a and b pregnancy counts, x and y loss counts.
-- Given x ≤ y, can the common stratum have at least as many losses
-- under the first strategy? All margins are on a common integer scale.
theorem reversal (a b x y w : Nat) (ha : w ≤ a) (hb : w ≤ b)
    (hx : x ≤ a) (hy : y ≤ b) (order : x ≤ y) :
    (∃ i j, possible a x w i ∧ possible b y w j ∧ j ≤ i) ↔
      y-x ≤ b-w := by
  constructor
  · rintro ⟨i,j,⟨u,h₁,h₂,h₃⟩,⟨v,h₄,h₅,h₆⟩,h⟩
    omega
  · intro h
    refine ⟨min x w,y-(b-w),?_,?_,?_⟩
    · rw [sharp _ _ _ _ ha]
      omega
    · rw [sharp _ _ _ _ hb]
      omega
    · omega

-- If at most 1/k of control-only pregnancies are lost, the required
-- control-only mass is at least k times the observed marginal difference.
theorem cap (b w x y i j u v k : Nat)
    (hx : x = i+u) (hy : y = j+v) (rev : j ≤ i)
    (bound : k*v ≤ b-w) : k*(y-x) ≤ b-w := by
  exact Nat.le_trans (Nat.mul_le_mul_left k (show y-x ≤ v by omega)) bound

end PregnancyOverlap
