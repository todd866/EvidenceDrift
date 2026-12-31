import Std
namespace CoercionReuse

theorem reportCounts (tp fn tn fp : Nat) (a : tp = 11) (b : tp+fn = 15)
    (c : tn = 92) (d : tn+fp = 100) :
    tp+fp = 19 ∧ tn+fn = 96 ∧ fp+fn = 12 := by omega

-- With the record as comparator, false discoveries among positive
-- reports exceed five times the false positive rate among record negatives.
theorem contrast : 8*100 > 5*8*19 := by decide
end CoercionReuse
