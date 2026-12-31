import Std
namespace Backing

-- A and B denote twice the work of the affected springs at the original stop,
-- before stiffness scaling. U and V collect other terms. Use common integer units.
theorem shared (A B U V k : Nat) (advance : A ≤ B) (rest : U ≤ V) :
    k*A + U ≤ k*B + V :=
  Nat.add_le_add (Nat.mul_le_mul_left k advance) rest

theorem crossing (A B U V k scale : Nat) (rest : U ≤ V) :
    scale * (A + U) ≤ k*B + scale*V ↔
    scale*A ≤ k*B + scale*(V-U) := by
  rw [Nat.mul_add, Nat.mul_sub]
  have h := Nat.mul_le_mul_left scale rest
  omega

-- With strictly increasing work, reaching the budget by the old stop suffices.
theorem stop (work : Nat → Nat) (old new budget : Nat)
    (strict : ∀ a b, a < b → work a < work b)
    (balance : work new = budget) (enough : budget ≤ work old) :
    new ≤ old := by
  apply Nat.le_of_not_gt
  intro h
  have bad := strict old new (by omega)
  omega
end Backing
