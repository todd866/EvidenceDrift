namespace SkullShare
-- The increment in squared multiple correlation is
-- (rSL-rSA*rLA)^2/(1-rLA^2). Scaled inequalities for the printed inputs.
theorem mainGain : (58*78-44*100)^2 * 2500 < 10000*(10000-78^2) := by decide
theorem adjustedGain : (58*80-46*100)^2 * 20000 < 10000*(10000-80^2) := by decide
-- Upper bound on SE of the difference from the triangle inequality.
theorem lower (se : Int) (h : se ≤ 99+67) :
    1464 ≤ 340*100 - 196*se := by omega
theorem signs : 585 < 5000 ∧ 19 < (585 : Nat) ∧ (-10 : Int)*4 < 0 ∧
    (-5 : Int)*4 < 0 := by decide
end SkullShare
