-- Twice the signed gap between two weighted contributions.
theorem symmetricGap (u v p q : Int) :
    2*(u*p-v*q) = (u+v)*(p-q)+(u-v)*(p+q) := by grind

theorem pooledDirection :
    221 > 144 ∧ 48 < 55 ∧ 48 - 19 > 55 - 43 := by decide
