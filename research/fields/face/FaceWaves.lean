import Std

-- Each triple is a ratio at age 4 in 1978/79, age 18 then, age 18 in 2013/14.
-- Units are tenths of a mm. Compare with conservative rounding endpoints.
def below (a b c d : Nat) : Prop :=
  (2*a+1)*(2*d+1) < (2*c-1)*(2*b-1)

-- Face height / width rises with age and falls across surveys at 18.
-- Nose width / head width rises in both comparisons.
theorem boys :
    below 914 1166 1231 1390 ∧ below 1207 1385 1231 1390 ∧
    below 256 1458 326 1595 ∧ below 326 1595 327 1550 := by
  unfold below
  decide

theorem girls :
    below 889 1132 1146 1327 ∧ below 1081 1324 1146 1327 ∧
    below 248 1412 298 1539 ∧ below 298 1539 310 1472 := by
  unfold below
  decide
