import Std
namespace CoercionPairs

-- x counts MPCS-high AND Ladder-low. Even when there are missing answers,
-- inclusion-exclusion applies to these two subsets of one eligible roster.
theorem overlap (aOnly bOnly x rest : Nat) :
    (aOnly+x)+(bOnly+x) ≤ (aOnly+bOnly+x+rest)+x := by omega

theorem coverage (n m l a b x : Nat)
    (high : 153*m ≤ 200*a) (low : 93*l ≤ 200*b)
    (unionBound : a+b ≤ n+x) :
    153*m+93*l ≤ 200*(n+x) := by omega

theorem complete (n x : Nat) (h : 153*n+93*n ≤ 200*(n+x)) :
    23*n ≤ 100*x := by omega

theorem missing (n m l x : Nat) (h : 153*m+93*l ≤ 200*(n+x))
    (hm : 9*n ≤ 10*m) (hl : 9*n ≤ 10*l) :
    107*n ≤ 1000*x := by omega

end CoercionPairs
