-- Common density, shape of void and material. Drop the common pi/32
-- from both section moduli. Dimensions in millimetres.
def axes (h b : Nat) := (b*h*h, h*b*b)

theorem index_reversal :
    12*33 > 16*22 ∧ (axes 22 12).1 < (axes 33 16).1 ∧
    (axes 22 12).2 < (axes 33 16).2 := by decide

-- A rise in aquatic costs or a fall in the benefit of preventing impact
-- can each invert an allocation decision. Only the sum is constrained.
def retained (impact loading water upkeep : Nat) : Prop :=
  water + upkeep < impact + loading

theorem two_histories :
    retained 4 2 1 3 ∧ ¬retained 1 2 1 3 ∧ ¬retained 4 2 4 3 := by
  unfold retained
  decide
