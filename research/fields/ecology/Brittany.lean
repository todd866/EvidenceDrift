import Std
namespace Brittany

-- Means are scaled by 600 to retain thirds of a hundredth.
-- Remove one grave at each site. Seven and four graves remain.
theorem dropPair (h t : Nat) (hi : h ≤ 46578) (lo : 27756 ≤ t)
    (bounded : t ≤ 152326) :
    4 * (334329 - h) > 7 * (152326 - t) + 16 * 600 * 7 * 4 := by
  omega

end Brittany
