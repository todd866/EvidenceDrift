import Std
-- Thousandths of a centimorgan. Six calls with mean at most 0.255 cM
-- and five other lengths at least 0.2 cM cannot include a 0.6 cM call.
theorem d17_longest (longest rest : Nat) (m : longest + rest ≤ 6 * 255)
    (r : 5 * 200 ≤ rest) : longest ≤ 530 := by omega

-- The two-standard-deviation age ranges do not order these specimens.
theorem altai_possible_orders :
    (∃ x y : Nat, (100 ≤ x ∧ x ≤ 120) ∧ (108 ≤ y ∧ y ≤ 128) ∧ x < y) ∧
    (∃ x y : Nat, (100 ≤ x ∧ x ≤ 120) ∧ (108 ≤ y ∧ y ≤ 128) ∧ y < x) := by
  exact ⟨⟨110,118,by decide⟩,⟨118,110,by decide⟩⟩
