-- a,w transferred autumn/winter, x,y autumn labels changed to summer
-- early and late, z,q winter labels changed to autumn early and late.
theorem joint_lower (a w x y z q : Nat)
    (transfer : a + w ≤ 2) (early : x ≤ 8+a) (late : y+a ≤ 3)
    (we : z ≤ w) (wl : q+w ≤ 9)
    (autumn : 20*(8+a-x+z) ≤ 13*(3-a-y+q))
    (winter : 13*(9-w-q) ≤ 20*(w-z)) :
    8 ≤ x+y+z+q := by omega

example : 20*4 < 13*7 ∧ 13*3 < 20*2 := by decide
