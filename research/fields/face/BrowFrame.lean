namespace BrowFrame

-- Compare fixed plans at 60% central and 20% each side. All four
-- gains are nonnegative counts in a common unit.
theorem centreWins (centre mix leftLoss rightLoss : Nat) :
    3*mix + leftLoss + rightLoss < 3*centre ↔
    5*(leftLoss + rightLoss) < 3*(leftLoss + rightLoss + 2*centre - 2*mix) := by
  omega

end BrowFrame
