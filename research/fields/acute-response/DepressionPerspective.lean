import Std
namespace DepressionPerspective

-- Currency units. At 80,000 per QALY the loss in 0.0001 QALYs costs 8 per unit.
def net (saving loss : Int) := saving - 8 * loss

theorem gerhards (loss : Int) :
    (net 484 loss < 0 ∧ net 1787 loss > 0) ↔
     61 ≤ loss ∧ loss ≤ 223 := by unfold net; omega

-- Two losses that both round to .01. The paired decision changes only in one.
theorem rounded :
    net 484 60 > 0 ∧ net 1787 60 > 0 ∧
    net 484 100 < 0 ∧ net 1787 100 > 0 := by decide

-- Compare opposite sides of the same three-arm experiment. At any common
-- threshold the third net benefit is forced by the first two in each view.
theorem shared (k : Int) :
    (5*k - 100*404) - (3*k - 100*693) = 2*k + 100*289 ∧
    (5*k + 100*1106) - (3*k - 100*705) = 2*k + 100*1811 := by omega
end DepressionPerspective
