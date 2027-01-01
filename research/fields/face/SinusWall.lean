namespace SinusWall
-- Hundredths of a millimetre. The common-slope numerator is bounded
-- by the sum of products of the two within-group standard deviations.
theorem right (cross : Int) (h : cross ≤ 109*945 + 77*769) :
    46*(945^2+769^2) - 235*cross > 20*(945^2+769^2) := by omega
theorem left :
    43*(813^2+672^2) - 422*(127*813 + 87*672) < (0 : Int) := by decide
-- Allow half a printed step in each mean and SD. Units now micrometres.
theorem rightRounded :
    450*(9445^2+7685^2) - 2360*(1095*9455 + 775*7695)
        > 190*(9445^2+7685^2) := by decide
end SinusWall
