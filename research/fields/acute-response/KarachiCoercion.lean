import Std

-- With integer scores and the given mean, the sum of squares must
-- be even. At either SD denominator it is at least 1186.
theorem at_most_eight (a b c d e : Nat)
    (high : b+c+d+e = 54)
    (total : a+2*b+3*c+4*d+5*e = 266)
    (squares : 1186 ≤ a+4*b+9*c+16*d+25*e) : b ≤ 8 := by
  omega

-- PES score counts 0..3. The rounded SD and mean allow only 290
-- squared points, making the low reported prevalence impossible.
theorem pes_high (a b c d : Nat)
    (n : a+b+c+d = 87) (total : b+2*c+3*d = 152)
    (sq : b+4*c+9*d = 290) : 61 ≤ c+d ∧ c+d ≤ 69 := by
  omega

theorem gap_survives (v i : Nat) (loss : v+i ≤ 8) :
    100 * (47-v) * 34 ≥ 100 * (7-i) * 53 + 52*53*34 := by
  omega
