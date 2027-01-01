-- In the worked landscape, C and M can share a plan, but no
-- plan covers H or D together with any different failure.
theorem threeInstructions (c h d : Nat) (ch : c ≠ h) (cd : c ≠ d)
    (hd : h ≠ d) : 2 ≤ max c (max h d) := by omega
