import Std
namespace Bouts
-- A return conditional on winning. A decisive loss bars all later appearances.
theorem oneLoss (losses : List Nat)
    (exitRule : ∀ x ∈ losses, x ≤ 1) :
    (losses.map (fun x => x * (x - 1))).sum = 0 := by
  induction losses with
  | nil => rfl
  | cons a t ih =>
    have h := exitRule a (by simp)
    have z : a - 1 = 0 := by omega
    simp [z, ih (fun x hx => exitRule x (by simp [hx]))]

-- Each new appearance pairs with every earlier appearance by this entrant.
theorem addAppearance (n : Nat) :
    (n+1)*n = n*(n-1) + 2*n := by
  cases n with
  | zero => rfl
  | succ k =>
    simp only [Nat.succ_sub_one, Nat.add_mul, Nat.mul_add, Nat.one_mul, Nat.mul_one]
    omega
end Bouts
