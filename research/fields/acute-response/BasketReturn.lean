import Std
namespace BasketReturn
-- The most generous union adds all emergency visits as distinct people.
-- Even adding everyone outside the outcome denominator leaves a gap.
theorem bound (brief full usual : Nat)
    (b : brief ≤ 3+3+(23-22)) (f : full ≤ 5+3+(41-41))
    (u : usual ≤ 3+4+(46-44)) :
    brief+3 ≤ 10 ∧ full+5 ≤ 13 ∧ usual+2 ≤ 11 ∧
    brief+full+usual+10 ≤ 34 := by omega

-- Neither contrast can change crude sign by resolving missing controls alone.
theorem direction (k : Nat) (hk : k ≤ 2) :
    5*46 > (3+k)*41 ∧ 13*46 > (11+k)*41 := by omega

theorem opposite : 3*44 < 4*41 ∧ 5*44 > 3*41 := by decide
end BasketReturn
