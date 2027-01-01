namespace InlandRelay

-- In 32 equiprobable outcomes the independent outputs have generating
-- polynomial (1+x)(3+x)^2. Coefficients count 0,1,2,3 lessons.
theorem equalMean :
    9 + 15 + 7 + 1 = 32 ∧ 0*9 + 1*15 + 2*7 + 3*1 = 32 := by decide

-- A single guaranteed forward lesson per district cannot grow the set
-- after the last direct input, even if nobody is lost to missed lessons.
theorem ceiling (active next collisions : Nat)
    (account : next + collisions = active) (small : active < 3) :
    next < 3 := by omega

end InlandRelay
