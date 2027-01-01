import Std
namespace Offshore

/-- Favour the missing-piece explanation by allowing only additions
of ABD to the springs and granophyre to the outcrop. -/
theorem parity (x y : Nat) (budget : x + y ≤ 15) :
    (1+x)*(3+y) < 11*9 := by
  have bound : (1+x)*(3+y) ≤ (1+x)*(3+(15-x)) :=
    Nat.mul_le_mul_left _ (by omega)
  suffices (1+x)*(3+(15-x)) < 11*9 from Nat.lt_of_le_of_lt bound this
  have h : x ≤ 15 := by omega
  exact (by decide : ∀ i : Fin 16, (1+i.val)*(3+(15-i.val)) < 11*9) ⟨x,by omega⟩
theorem attained : (1+8)*(3+8) = 11*9 := by decide
end Offshore
