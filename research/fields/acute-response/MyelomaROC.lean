import Std

namespace MyelomaROC

-- Lower values indicate disease. Double credit to count ties exactly.
def credit (x y : Nat) : Nat := if x < y then 2 else if x = y then 1 else 0

def points (xs ys : List Nat) : Nat :=
  (xs.map fun x => (ys.map (credit x)).sum).sum

theorem row (x t : Nat) (hx : x < t) (ys : List Nat) :
    2 * (ys.filter (fun y => decide (t ≤ y))).length ≤ (ys.map (credit x)).sum := by
  induction ys with
  | nil => simp
  | cons y ys ih =>
    by_cases h : t ≤ y
    · simp [h, credit, Nat.lt_of_lt_of_le hx h]
      omega
    · simp [h]
      omega

theorem lower (xs ys : List Nat) (t : Nat) :
    (xs.filter (fun x => decide (x < t))).length *
      (2 * (ys.filter (fun y => decide (t ≤ y))).length) ≤ points xs ys := by
  unfold points
  induction xs with
  | nil => simp
  | cons x xs ih =>
    by_cases h : x < t
    · have a := row x t h ys
      simp [h, Nat.add_mul]
      omega
    · simp [h]
      omega

-- AUC rounded to .711 is at most .7115. Denominator is twice 30 × 30.
theorem conflict (xs ys : List Nat) (t : Nat)
    (n : xs.length = 30) (m : ys.length = 30)
    (tp : (xs.filter (fun x => decide (x < t))).length = 24)
    (tn : (ys.filter (fun y => decide (t ≤ y))).length = 30)
    (auc : 10000 * points xs ys ≤ 7115 * (2 * xs.length * ys.length)) : False := by
  have bound := lower xs ys t
  rw [tp, tn] at bound
  rw [n, m] at auc
  omega

end MyelomaROC
