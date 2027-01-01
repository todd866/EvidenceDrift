-- Within-group edges count once toward each margin.
theorem crossBalance (withinGroup givenOutside receivedOutside : Int) :
    (withinGroup + givenOutside) - (withinGroup + receivedOutside) =
      givenOutside - receivedOutside := by omega

-- Integer weights for the four dyad states. Cross-multiplication
-- avoids division. Reciprocal mass cancels from the flow numerator.
theorem dyadNet (empty forward reverse both : Nat)
    (base : 1 ≤ empty) :
    forward + both ≤ reverse + both + forward * (empty + forward + reverse + both) := by
  have h := Nat.mul_le_mul_left forward (show 1 ≤ empty + forward + reverse + both by omega)
  omega

theorem singleMargin (n : Nat) (lo : 548 < n) (hi : n < 550) : n = 549 := by omega
