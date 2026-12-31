-- Cross-multiply by 31*30. A and B count positive assault ratings
-- where parties settle matters and where authorities intervene.
def belowForce (a b : Nat) : Prop := 30*a + 31*5 < 30*19 + 31*b

-- Give every missing rating in the first group a positive outcome,
-- and every missing rating in the second a negative one.
theorem all_completions (u v : Nat) (hu : u ≤ 7) :
    belowForce (19+u) (13+v) ∧ belowForce (18+u) (11+v) ∧
    belowForce (14+u) (9+v) ∧ belowForce (13+u) (9+v) ∧
    belowForce (8+u) (7+v) ∧ belowForce (7+u) (6+v) ∧
    belowForce (5+u) (4+v) := by
  unfold belowForce
  omega

-- Changing one resolved low rating to a positive in the first group
-- can erase this ordering for the threshold at code 3.
theorem one_change : ¬belowForce (19+7) 11 := by unfold belowForce; decide

-- Institutional force is excluded by the question. Keeping the same
-- observed counts, 14 additional societies with frequent institutional force alone would reverse the combined classification.
theorem omitted_channel :
    30*19 > 31*5 ∧ 30*19 < 31*(5+14) := by decide
