namespace HubOasis

-- Fixed point scores. Shift r by s with the fitted difference d held fixed.
theorem shift (r d s : Int) :
    (r+s+d)*(r+s+d) - (r+s)*(r+s) =
    (r+d)*(r+d) - r*r + 2*s*d := by
  simp only [Int.add_mul, Int.mul_add]
  rw [Int.mul_comm d s, Int.two_mul]
  simp only [Int.add_mul]
  omega

-- Rounded contributions in units of 10^-11 squared KB.
theorem direct :
    (28204 + 40333 + 197184 - 91209 : Int) > 0 ∧
    (28204 + 40333 - 91209 : Int) < 0 := by decide

end HubOasis
