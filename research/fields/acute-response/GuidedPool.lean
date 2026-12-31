import Std
namespace GuidedPool
-- Thousandths of one percentage point. Model the printed 3.29 and
-- interval 0.60 to 5.98 with half a final digit of rounding allowed.
-- h is the normal interval half-width. The ratio 2.776/1.96 is
-- a lower bound on the multiplier under the specified 4-df rule.
theorem rounding (m h wider : Int)
    (lo : m-h ≤ 605) (hi : 5975 ≤ m+h)
    (floorWidth : 2776*h ≤ 1960*wider) : m-wider < 0 := by omega

-- Dates from the individual reports, ordered as in the forest plot.
def years := [2020,2020,2022,2019,2022]
theorem windows :
    years.filter (· ≥ 2020) = [2020,2020,2022,2022] ∧
    years.filter (· > 2020) = [2022,2022] := by decide
end GuidedPool
