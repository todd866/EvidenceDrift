import Std
namespace Demo

-- Sample variances in hundredths. Keep 45 treatment degrees of freedom.
-- Cross-multiply the two pooled variances. Only control weight changes.
theorem smallerPool (low high : Int) (h : low < high) :
    (45*low + 18*high)*81 < (45*low + 36*high)*63 := by omega

-- A common additive shift cannot change the between-arm contrast.
theorem shift (x y c : Int) : (x+c)-(y+c)=x-y := by omega

-- Hundredths of a day. Converting the printed attendance rates over
-- ten days gives 1.52 and 1.54. The review adds 23.70 to both.
theorem sameGap :
    (2522 : Int) - 152 = 2370 ∧ (2524 : Int) - 154 = 2370 ∧
    (2522 : Int) - 2524 = 152 - 154 := by decide
end Demo
