/- What site classifications can establish about a numeric rule. -/
namespace Volume

def sameOn (observed : Nat → Prop) (a b : Nat) :=
  ∀ n, observed n → (a ≤ n ↔ b ≤ n)

theorem band (observed : Nat → Prop) (lo hi k : Nat)
    (left : observed lo) (right : observed hi)
    (gap : ∀ n, observed n → n ≤ lo ∨ hi ≤ n) (hl : lo < k) (hr : k ≤ hi)
    (b : Nat) : sameOn observed k b ↔ lo < b ∧ b ≤ hi := by
  constructor
  · intro h
    have l := h lo left
    have r := h hi right
    omega
  · intro bounds n hn
    have g := gap n hn
    omega

-- Equal observed classifications can imply different decisions at a new site.
theorem separate (a b : Nat) (h : a < b) :
    ∃ n, a ≤ n ∧ ¬ b ≤ n := by
  exact ⟨a, Nat.le_refl _, Nat.not_le.mpr h⟩

-- A regional total can meet the rule when neither constituent site does.
example : 210 < 240 ∧ 224 < 240 ∧ 240 ≤ 210 + 224 := by decide
end Volume
