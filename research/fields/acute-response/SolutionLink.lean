import Std

namespace SolutionLink

-- i and j count responders who are both event-free and functionally remitted.
-- gap / (4758 * 3915) is the venlafaxine minus vortioxetine difference
-- of the two within-responder functional-remission risk differences.
def gap (i j : Int) : Int :=
  4758 * (132*j - 2385) - 3915 * (139*i - 3599)

theorem reversal (i j : Int) (hi : 0 ≤ i) (wins : 226*i < 211*j) :
    gap 0 1 ≤ gap i j := by
  have k : j ≥ i+1 := by omega
  unfold gap
  omega

theorem nonnegative (i j : Int) (hi : 139*i ≥ 3599)
    (wins : 226*i < 211*j) : gap 26 28 ≤ gap i j := by
  have h : i ≥ 26 := by omega
  have k : j ≥ i+2 := by omega
  unfold gap
  omega

theorem attainable :
    0 ≤ (26 : Int) ∧ 26 ≤ 59 ∧ 28 ≤ 45 ∧
    139*26 ≥ 3599 ∧ 132*28 ≥ 2385 ∧ 226*26 < 211*28 := by decide

theorem fivePoints (i j : Int) (hi : 139*i ≥ 3599)
    (wins : 20 * (211*j - 226*i) ≥ 211*226) : gap 26 40 ≤ gap i j := by
  have h : i ≥ 26 := by omega
  have k : j ≥ i+14 := by omega
  unfold gap
  omega

end SolutionLink
