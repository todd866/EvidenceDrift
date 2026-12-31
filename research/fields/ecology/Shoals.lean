import Std
namespace Shoals

-- Counts of simultaneous requests after allowing the paired rain option.
def served (cap : Nat) (requests : List Nat) : Nat :=
  (requests.map (min cap)).sum

def openYears : List Nat := [7, 1, 3, 17, 2, 12, 13, 16, 14]
def lowYears : List Nat := [14, 12, 4]

theorem limit (c : Nat) (xs : List Nat) : served c xs ≤ c * xs.length := by
  induction xs with
  | nil => simp [served]
  | cons x xs ih =>
    simp only [served, List.map_cons, List.sum_cons, List.length_cons, Nat.mul_succ] at *
    omega

theorem crossover :
    served 5 openYears = 36 ∧ served 5 (openYears ++ lowYears) = 50 ∧
    served 7 openYears = 48 ∧ served 8 openYears = 53 ∧
    (∀ c : Nat, c ≤ 7 → served c openYears ≤ 50) := by
  refine ⟨by decide, by decide, by decide, by decide, ?_⟩
  intro c h
  simp [served, openYears]
  omega
end Shoals
