import Std
namespace Lids

-- A winning batch contributes at most 15 excess marks.
theorem repeated (wins raw cooked : Nat) (cap : raw ≤ cooked + 15*wins)
    (r : 66 ≤ raw) (c : cooked ≤ 13) : 4 ≤ wins := by omega

-- r,c are nonnegative weights on the two processing modes. Even if
-- two notches disappear from each arm, neither has the ancient pit share.
theorem shape (r c : Nat) (h : 0 < r+c) :
    34*(5*r+2*c) < 14*(66*r+11*c) := by omega

-- Same raw share (numerator r over denominator d) cannot reproduce
-- 14/189 pits with raw 5/90 and cooked 2/90.
theorem pits (r d : Nat) (valid : r ≤ d) (pos : 0 < d) :
    189*(5*r+2*(d-r)) < 14*90*d := by omega
end Lids
