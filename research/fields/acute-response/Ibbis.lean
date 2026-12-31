import Std
namespace Ibbis

-- Cross multiply raw event proportions. The two endpoints rank the arms differently.
theorem ordering :
    160*203 > 149*206 ∧ (160-41)*203 < (149-26)*206 := by decide

-- x, y count returners with subsequent absence longer than eight weeks.
-- The reported >=4-week counts constrain but cannot identify their ordering.
theorem durationBounds (x y : Nat) (hx : x ≤ 41) (hy : y ≤ 26) :
    (119*203 : Int) - 149*206 ≤ (160-(x:Int))*203 - (149-(y:Int))*206 ∧
    (160-(x:Int))*203 - (149-(y:Int))*206 ≤ 160*203 - 123*206 := by omega

-- Even supposing the same fraction progress to longer absence, the
-- sign switches when the common fraction crosses 1786 / 2967.
theorem fraction (k d : Int) :
    (160*d-41*k)*203 - (149*d-26*k)*206 = 1786*d-2967*k := by omega
end Ibbis
