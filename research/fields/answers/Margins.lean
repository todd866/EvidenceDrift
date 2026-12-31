import Std
namespace Margins

-- Units are half tenths of one percent. The smaller group's label
-- is 0.9%, the larger percentage 1.2%. Both have upper bound 1.25%.
theorem incompatible (a b x y : Nat) (positive : 0 < a + b)
    (left : 2000*x ≤ 25*a) (right : 2000*y ≤ 19*b)
    (pooled : 103*(a+b) ≤ 2000*(x+y)) : False := by omega

-- Two protocols, same people. Net movement can be small while
-- many individuals cross in either direction.
theorem turnover (both onlyA onlyB : Nat) (h : onlyA ≤ onlyB) :
    onlyA + onlyB = ((both + onlyB) - (both + onlyA)) + 2*onlyA := by omega
end Margins
