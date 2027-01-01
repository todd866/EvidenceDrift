import Std

namespace MrGrid
-- Counts of the remaining integer responses at scores 0,1,2,3.
theorem constipation (a b c : Nat) (s : a + 2*b + 3*c = 19)
    (q : a + 4*b + 9*c = 17) : False := by omega

theorem diarrhoea (a b c : Nat) (s : a + 2*b + 3*c = 3)
    (q : a + 4*b + 9*c = 7) : False := by omega

theorem cognitive (xs : List Nat) (h : ∀ x ∈ xs, x ≤ 6)
    (moments : (xs.sum = 534 ∧ (xs.map (fun x => x*x)).sum = 3216) ∨
               (xs.sum = 535 ∧ (xs.map (fun x => x*x)).sum = 3227)) : False := by
  have cap : (xs.map (fun x => x*x)).sum ≤ 6*xs.sum := by
    clear moments
    induction xs with
    | nil => simp
    | cons x tail ih =>
      simp at h
      have head := Nat.mul_le_mul_right x h.1
      have rest := ih h.2
      simp only [List.map_cons, List.sum_cons]
      omega
  omega
end MrGrid
