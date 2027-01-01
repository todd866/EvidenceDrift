namespace FrontalBlock
-- Squared residual numerator in common units. The cross term cannot
-- exceed the product of lengths (after absorbing the sign).
theorem alignedLowerBound (sumSquares cross maxCross : Int)
    (h : cross ≤ maxCross) :
    sumSquares - 2*maxCross ≤ sumSquares - 2*cross := by omega

-- Three genome-wide significant neighbours lie in the distance window.
example : 4286 < 250000 ∧ 113715 < 250000 ∧ 185945 < 250000 := by decide
end FrontalBlock
