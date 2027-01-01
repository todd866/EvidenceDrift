namespace CoachingTime

-- All means in thousandths of a PHQ-9 point. Cross multiply the
-- difference in mean changes (usual care minus intervention).
def advantage (bI bC yI yC missingI : Int) : Int :=
  158 * (155*yC + 6*6000 - 161*bC) -
  161 * (132*yI + 26*missingI - 158*bI)

-- Conditional on the stated denominators and unadjusted marginal means.
-- The unobserved control mean is held at 6 throughout.
theorem opposite (bI bC yI yC : Int)
    (a : 4995 ≤ bI ∧ bI ≤ 5005) (b : 5355 ≤ bC ∧ bC ≤ 5365)
    (c : 4805 ≤ yI ∧ yI ≤ 4815) (d : 5685 ≤ yC ∧ yC ≤ 5695) :
    0 < advantage bI bC yI yC 7000 ∧
    advantage bI bC yI yC 9000 < 0 := by
  unfold advantage
  omega

-- The marginal intervention change cannot round to the value
-- printed in the trial's change table, even allowing for rounding.
theorem distinct (b y change : Int)
    (a : 4995 ≤ b ∧ b ≤ 5005) (bnd : 4805 ≤ y ∧ y ≤ 4815)
    (p : -345 ≤ change ∧ change ≤ -335) : change < y - b := by omega
end CoachingTime
