import Std
namespace Voyages

-- Add the lower bounds on the scores of individual copied components.
def score : List (Nat × Nat) → Nat
  | [] => 0
  | (mass, value) :: xs => mass * value + score xs

def total : List (Nat × Nat) → Nat
  | [] => 0
  | (mass, _) :: xs => mass + total xs

theorem floorSum (xs : List (Nat × Nat)) (b : Nat)
    (h : ∀ x ∈ xs, b ≤ x.2) : total xs * b ≤ score xs := by
  induction xs with
  | nil => simp [total, score]
  | cons x xs ih =>
    rcases x with ⟨m, v⟩
    simp only [total, score, Nat.add_mul]
    exact Nat.add_le_add (Nat.mul_le_mul_left m (h (m,v) (by simp)))
      (ih (fun x hx => h x (by simp [hx])))

-- Given the two externally checked integer witnesses and a common mass unit.
theorem ceiling (n d unit : Nat) (hu : 0 < unit)
    (hn : n * 10000011460 ≤ unit * 6296679420)
    (hd : d * 10000033480 ≤ unit * 1267351560) :
    100 * n < 63 * unit ∧ 1000 * d < 127 * unit := by omega

-- Uniform dilution cancels in a local-to-genomewide ratio.
theorem scale (localCount meanCount factor : Nat) :
    (factor * localCount) * meanCount = localCount * (factor * meanCount) := by
  rw [Nat.mul_comm factor localCount, Nat.mul_assoc]
end Voyages
