import Std
namespace Succession

/-- At most one comparison in each shared stratum. Only the first
stratum has any denials. Both endpoints below have feasible allocations. -/
theorem bounds (denied admitted other : Nat)
    (first : denied + admitted ≤ 1) (second : other ≤ 1)
    (full : denied + admitted + other = 2) :
    other = 1 ∧ (denied = 0 ∨ denied = 1) := by omega

theorem sharp (d : Nat) :
    (∃ a b : Nat, d ≤ 6 ∧ a ≤ 2 ∧ b ≤ 1 ∧ d+a ≤ 1 ∧ d+a+b = 2) ↔
      d = 0 ∨ d = 1 := by
  constructor
  · rintro ⟨a,b,_,_,_,h,k⟩
    omega
  · intro h
    exact ⟨1-d,1,by omega,by omega,by omega,by omega,by omega⟩
end Succession
