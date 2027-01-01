namespace BeadMap
-- Each object belongs to one type. With at least one object of each
-- observed type, additional copies can reverse any richness ranking.
theorem reversal (a b : Nat) (ha : 0 < a) (h : a < b) :
    ∃ copies : Nat, a * copies > b ∧ a < b := by
  refine ⟨b + 1, ?_, h⟩
  have ht := Nat.mul_le_mul_right (b + 1) ha
  simp at ht
  omega
end BeadMap
