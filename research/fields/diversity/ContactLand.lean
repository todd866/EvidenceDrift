import Std
-- Fixed cap, integral distances and times. The least approach distance
-- among all admissible split nodes determines feasibility.
theorem contact_at_cap {Node : Type} (ok : Node → Prop) (d : Node → Nat)
    (best : Node) (valid : ok best) (least : ∀ i, ok i → d best ≤ d i)
    (r t : Nat) :
    (∃ i, ok i ∧ d i ≤ r*t) ↔ d best ≤ r*t := by
  constructor
  · rintro ⟨i, hi, h⟩
    exact Nat.le_trans (least i hi) h
  · exact fun h => ⟨best, valid, h⟩

theorem earlier_contact (d r t u : Nat) (h : d ≤ r*t) (e : t ≤ u) :
    d ≤ r*u := Nat.le_trans h (Nat.mul_le_mul_left r e)
