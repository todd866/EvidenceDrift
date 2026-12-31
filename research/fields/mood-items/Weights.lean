import Std

-- Integer units of 0.00001 HDRS points. Each list entry is a fitted contrast.
def items : List Int :=
  [12890,3774,4244,-14660,-17000,-16160,-6811,4262,-545,5017,-7407,-12520,
   -3220,-5571,-514,-13600,-942]

example : items.sum = -68763 := by decide
example : items.sum - (-14660-17000-16160-12520-13600) = 5177 := by decide

-- w/d is the common weight of sleep, appetite and weight items relative
-- to one for each other item. A positive score favours the SSRI.
theorem switch (w d : Int) :
    0 < 5177*d + (-73940)*w ↔ 73940*w < 5177*d := by omega

theorem four_insufficient (removed : Int) (h : -17000*4 ≤ removed) :
    -68763 - removed < 0 := by omega

-- Micro-points, week six. Is the reconstructed score positive under
-- both methods when w/d is the relative weight of the five items?
theorem both_methods (w d : Int) (hd : 0 < d) :
    (0 < 51770*d - 739400*w ∧ 0 < 31024*d - 941100*w) ↔
    941100*w < 31024*d := by omega
