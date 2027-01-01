import Std
-- Fréchet bounds conditional on counts permitted by S9 and S10 at 100 ka.
theorem pulse_joint (date fraction both : Nat)
    (a : 203 ≤ date) (b : 143 ≤ fraction) (c : fraction ≤ 145)
    (d : both ≤ fraction) (u : date + fraction ≤ 300 + both) :
    46 ≤ both ∧ both ≤ 145 := by omega

-- Under a raw acceptance-count ratio at least 122.5.
theorem pulse_denominator (alt null : Nat) (h : alt ≤ 300)
    (r : 245 * null ≤ 2 * alt) : null ≤ 2 := by omega
