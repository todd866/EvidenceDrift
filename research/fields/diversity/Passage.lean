import Std
namespace Passage

-- Headcounts in the modelled female population just before a transfer.
theorem transfer (a b leave lost : Nat) (ok : lost ≤ leave) (atHome : leave ≤ a) :
    (a - leave) + (b + (leave - lost)) + lost = a + b := by omega

-- To leave both sites above their warning levels, at least 26 must
-- remain. A regional total of 25 is above the regional warning point.
theorem floor (a b : Nat) (border : a + b = 25) : a ≤ 12 ∨ b ≤ 12 := by omega

-- Extra arrivals cannot restore both sites in one step if too many leave.
theorem window (a b leave lost : Nat) (ok : lost ≤ leave) (atHome : leave ≤ a) :
    (13 ≤ a - leave ∧ 13 ≤ b + (leave - lost)) ↔
    (13 + leave ≤ a ∧ 13 + lost ≤ b + leave) := by omega

-- With 20 potential travellers, departure chance 1/10 and loss 1/20,
-- at least two deaths cause a regional warning at total size 26.
-- Sum the zero and one terms of the two binomial distributions by
-- multiplying through by the common denominator.
theorem clustered :
    6 * (200^20 - 199^20 - 20 * 199^19) * (20 * 10^20) <
       (10^20 - 9^20 - 20 * 9^19) * 200^20 ∧
    (10^20 - 9^20 - 20 * 9^19) * 200^20 <
       7 * (200^20 - 199^20 - 20 * 199^19) * (20 * 10^20) := by decide
end Passage
