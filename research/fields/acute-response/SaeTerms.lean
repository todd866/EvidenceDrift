import Std
namespace SaeTerms

/- For each affected person subtract one from the number of distinct
   reported terms. People with zero terms are outside the list. -/
def multiple : List Nat → Nat
 | [] => 0
 | x :: xs => (if 0 < x then 1 else 0) + multiple xs

theorem excess_bound (xs : List Nat) (extra : Nat)
    (cap : ∀ x ∈ xs, x ≤ extra) :
    multiple xs ≤ xs.sum ∧ xs.sum ≤ extra * multiple xs := by
  induction xs with
  | nil => simp [multiple]
  | cons x xs ih =>
    have step := ih (fun y hy => cap y (by simp [hy]))
    have hx := cap x (by simp)
    rw [multiple, List.sum_cons, Nat.mul_add]
    by_cases h : 0 < x
    · simp [h]; omega
    · simp [h]; omega

theorem two_terms (xs : List Nat) (cap : ∀ x ∈ xs, x ≤ 1) :
    multiple xs = xs.sum := by
  have := excess_bound xs 1 cap
  omega
end SaeTerms
