import Std
namespace Plane

-- Common integer scale. A lower bound survives pruning if the new
-- upper witness is at least as early as the previous one.
theorem pruning (old new tol discarded : Int) (better : new ≤ old)
    (drop : old - tol ≤ discarded) : new - tol ≤ discarded := by omega

-- Bracket each of the three contacts by an upper witness and a tolerance.
-- A switch cannot be due to the choice of point within those brackets.
theorem switch (eye bone modified e b m tol : Int)
    (he : e - tol ≤ eye ∧ eye ≤ e)
    (hb : b - tol ≤ bone ∧ bone ≤ b)
    (hm : m - tol ≤ modified ∧ modified ≤ m)
    (before : e < b - tol) (after : m < e - tol) :
    modified < eye ∧ eye < bone := by omega

-- Two distinct paths can cover an entire depth interval jointly.
-- Units are arbitrary. No assumption about a distribution of offsets.
theorem coverage (lo hi a b c d x : Int) (left : a < lo) (right : hi < d)
    (overlap : c < b) (inside : lo ≤ x ∧ x ≤ hi) :
    (a < x ∧ x < b) ∨ (c < x ∧ x < d) := by omega

end Plane
