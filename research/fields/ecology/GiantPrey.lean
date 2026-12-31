import Std
namespace GiantPrey

-- Inclusion-exclusion for distinct remains carrying cut or percussion marks.
theorem bounds (c p both u n : Nat) (left : both ≤ c) (right : both ≤ p)
    (account : u + both = c + p) (inside : u ≤ n) :
    max c p ≤ u ∧ u ≤ min n (c+p) := by omega

theorem reversal (a b : Nat) (a₁ : 2 ≤ a) (a₂ : a ≤ 4)
    (b₁ : 13 ≤ b) (b₂ : b ≤ 23) :
    b*4 < a*60 ∧ a*484 < b*151 := by omega

theorem buffalo (named other : Nat) (room : other ≤ 1) (cuts : named + other = 2) :
    1 ≤ named := by omega

theorem threshold (k : Nat) :
    2*(60+k) < (23+k)*4 ↔ 15 ≤ k := by omega
end GiantPrey
