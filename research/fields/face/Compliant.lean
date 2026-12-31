import Std
namespace Compliant

-- At first eye contact, x is the nonnegative compression of one
-- surface cell. The common stiffness and one-half factor are omitted.
theorem capacity (cells : List (Nat × Nat))
    (h : ∀ p ∈ cells, p.1 ≤ p.2) :
    (cells.map fun p => p.1*p.1).sum ≤ (cells.map fun p => p.2*p.2).sum := by
  induction cells with
  | nil => simp
  | cons p ps ih =>
    have step := h p (by simp)
    have tail := ih (fun q hq => h q (by simp [hq]))
    simp only [List.map_cons, List.sum_cons]
    exact Nat.add_le_add (Nat.mul_le_mul step step) tail

-- Positive eye compression requires strictly more than the work at
-- first touch. Capacity at equality counts as zero compression.
theorem window (old new budget : Nat) :
    (old < budget ∧ ¬ new < budget) ↔ old < budget ∧ budget ≤ new := by
  omega

-- Equal total squared compression, yet greater summed reaction and
-- lower eye compression with two bone springs and one eye spring.
example : 0*0 + 0*0 + 5*5 = 3*3 + 0*0 + 4*4 ∧
    0+0+5 < 3+0+4 ∧ 4 < 5 := by decide
end Compliant
