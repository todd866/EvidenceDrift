import Std

namespace ThyroidPairs

-- A and B both evaluate the same n images. Count errors, not predictions.
def Joint (n a b h : Nat) : Prop :=
  ∃ onlyA onlyB correct : Nat,
    h + onlyA = a ∧ h + onlyB = b ∧ h + onlyA + onlyB + correct = n

theorem possible (n a b h : Nat) :
    Joint n a b h ↔ h ≤ a ∧ h ≤ b ∧ a + b ≤ n + h := by
  unfold Joint
  constructor
  · rintro ⟨x, y, z, hx, hy, hz⟩
    omega
  · rintro ⟨ha, hb, hn⟩
    exact ⟨a - h, b - h, n + h - (a + b), by omega⟩

-- The two classes must be matched separately. Every overlap 0..22 works.
theorem thyroid (h : Nat) :
    (∃ c d : Nat, Joint 801 11 12 c ∧ Joint 656 11 16 d ∧ c + d = h) ↔ h ≤ 22 := by
  simp only [possible]
  constructor
  · rintro ⟨c, d, hc, hd, he⟩
    omega
  · intro hh
    exact ⟨min h 11, h - min h 11, by omega⟩

-- The net improvement by six coexists with up to 22 newly wrong images.
theorem switches (h x y : Nat) (a : h + x = 22) (b : h + y = 28) :
    y = x + 6 ∧ x ≤ 22 ∧ x + y + 2*h = 50 := by omega

end ThyroidPairs
