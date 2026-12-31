-- Compare each dose to its own placebo using positive denominators.
theorem pulseRows :
    18*176 > 3*178 ∧ 11*176 > 3*179 ∧ 17*176 > 3*180 ∧
    13*186 > 0*188 ∧ 11*186 > 0*188 ∧ 9*182 > 4*175 := by decide

-- Combining positively weighted cross-products preserves the direction.
theorem combineDirection (a b c d w v : Nat)
    (h : b < a) (k : d < c) (p : 0 < w) (q : 0 < v) :
    w*b + v*d < w*a + v*c :=
  Nat.add_lt_add (Nat.mul_lt_mul_of_pos_left h p) (Nat.mul_lt_mul_of_pos_left k q)

theorem counts :
    18+11+17+13+11+9 = 79 ∧ 3+0+4 = 7 ∧ 3*3+2*0+4 = 13 ∧
    176+186+182 = 544 ∧ 3*176+2*186+182 = 1082 := by decide
