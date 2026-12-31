import Std
namespace AdultBrow

-- p/q male among younger adults. Compare (3q+12p)/(60q)
-- with a half-and-half reference (2+23)/120.
theorem crossing (p q : Nat) :
    2*(3*q+12*p) > 25*q ↔ 24*p > 19*q := by omega

-- At p/q = 3/4, the central grade comparison survives assigning
-- every missing score in the older groups either way.
theorem incomplete (m o : Nat) (hm : m ≤ 2) (ho : o ≤ 2) :
    2*60*62 < 5*(2*62+(23+m)*60) ∧
    2*60*60 > 5*(3*60+(14+o)*60) := by omega
end AdultBrow
