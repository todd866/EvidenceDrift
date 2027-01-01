-- In a complete undirected graph the sum of fitted endpoint effects
-- incident on one animal is (n-2) times its effect plus the total.
theorem centeredEndpoint (n effect total observed : Int)
    (fit : (n-2)*effect = observed-total) :
    observed - ((n-1)*effect + (total-effect)) = 0 := by grind

-- At double exposure, a count ratio between one and two reverses.
theorem doubleExposure (a b na nb : Nat)
    (more : b * na < a * nb) (less : a * nb < 2 * (b * na)) :
    b * na < a * nb ∧ a * nb < b * (2 * na) := by
  constructor
  · exact more
  · rw [← Nat.mul_assoc, Nat.mul_comm b 2, Nat.mul_assoc]
    exact less
