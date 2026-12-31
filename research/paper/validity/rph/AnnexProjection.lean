namespace AnnexProjection

-- Cross-multiplied check for baseline b/1000 and odds ratio n/d.
def roundsTo (b n d y : Nat) : Prop :=
  let den := d * (1000-b) + n * b
  0 < den ∧ (2*y-1)*den ≤ 2000*n*b ∧ 2000*n*b < (2*y+1)*den

-- A rounded baseline and odds ratio reproduce the printed target.
example : roundsTo 417 786 100 849 := by unfold roundsTo; decide

-- On the exact trial proportions, the inverse ordering gives the
-- other arm, and using the reciprocal in the wrong order overshoots.
def transform (events total n d : Nat) : Nat × Nat :=
  (events*n, (total-events)*d + events*n)

def agrees (x : Nat × Nat) (events total : Nat) : Prop :=
  x.1*total = x.2*events

example : agrees (transform 10 24 7 55) 2 24 := by unfold agrees transform; decide
example : agrees (transform 2 24 55 7) 10 24 := by unfold agrees transform; decide

theorem wrongWay (a b n : Nat) (h : a < b) (hb : b < n) :
    a * (n-b) < b * (n-a) := by
  exact Nat.lt_trans (Nat.mul_lt_mul_of_pos_right h (Nat.sub_pos_of_lt hb))
    (Nat.mul_lt_mul_of_pos_left (by omega) (by omega))

end AnnexProjection
