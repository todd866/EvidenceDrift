import Std
namespace InlandLimpets

-- Allowances are grade times horizontal distances in a common unit.
theorem separated (a b c ab bc ac w : Int) (hw : 0 ≤ w)
    (triangle : ac ≤ ab + bc)
    (left : w + ab < b - a) (right : w + bc < c - b) :
    w + ac < c - a := by omega

-- Conservative millimetre bounds on two adjacent rises and slope allowances.
theorem witness (a b c ab bc ac : Int)
    (first : 151 ≤ b - a) (second : 145 ≤ c - b)
    (h : ab ≤ 52) (k : bc ≤ 84) (tri : ac ≤ ab + bc) :
    50 + ab < b - a ∧ 50 + bc < c - b ∧ 50 + ac < c - a := by omega

theorem threeBands (a b c : Bool) (x : a ≠ b) (y : b ≠ c) (z : a ≠ c) :
    False := by cases a <;> cases b <;> cases c <;> simp_all
end InlandLimpets
