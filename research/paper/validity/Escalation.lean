import Std

namespace Escalation

-- Additive outcome totals on a common integer scale. Larger is better.
-- A trial randomises the low-response stratum. In the other stratum only
-- usual care is observed. These are population inputs, not sample estimates.
structure World where
  lowUsual : Int
  lowAdd : Int
  highUsual : Int
  highAdd : Int

def seen (w : World) := (w.lowUsual, w.lowAdd, w.highUsual)
def usual (w : World) := w.lowUsual + w.highUsual
def selective (w : World) := w.lowAdd + w.highUsual
def universal (w : World) := w.lowAdd + w.highAdd

theorem identified (v w : World) (same : seen v = seen w) :
    selective v - usual v = selective w - usual w := by
  simp [seen] at same
  simp [selective, usual, same.1, same.2.1, same.2.2]

theorem reversal (w : World) (gain : w.lowUsual < w.lowAdd) :
    ∃ v u : World, seen v = seen w ∧ seen u = seen w ∧
      usual v < selective v ∧ usual u < selective u ∧
      universal v < selective v ∧ selective u < universal u := by
  refine ⟨{w with highAdd := w.highUsual - 1},
          {w with highAdd := w.highUsual + 1}, rfl, rfl, ?_⟩
  simp only [usual, selective, universal]
  omega

theorem optimalAmongThree (w : World) :
    (usual w ≤ selective w ∧ universal w ≤ selective w) ↔
    (w.lowUsual ≤ w.lowAdd ∧ w.highAdd ≤ w.highUsual) := by
  simp only [usual, selective, universal]
  omega

#print axioms identified
#print axioms reversal
#print axioms optimalAmongThree
end Escalation
