-- Even giving all four unlocated nonresponses to the adjacent category,
-- 10/(17+near) exceeds 7/(30+onSite) and 14/(54+far) by over 1/5.
-- Bound the adjacent rate below by 10/21, then clear denominators.
theorem locationGap (onSite near far : Nat) (h : onSite + near + far = 4) :
    17 + near ≤ 21 ∧
    5*10*(30+onSite) > 5*7*21 + 21*(30+onSite) ∧
    5*10*(54+far) > 5*14*21 + 21*(54+far) := by omega
