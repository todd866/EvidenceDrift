import Std
namespace PathControl

-- For a three-tip genealogy with human samples at zero and the archaic
-- at age s, the two paths starting at the first human intersect along
-- a branch of length shared. All times are in fixed integer units.
theorem sharedPath (hh ha hb s shared : Int)
    (tree : 2*shared = 2*hh + (2*ha-s) - (2*hb-s)) :
    shared = hh + ha - hb := by omega

-- Rounding the low-score threshold to a conservative 15% for comparison.
theorem sparse (low : Nat) (h : low ≤ 114) : 100*low < 15*4096 := by omega
end PathControl
