import Std
namespace PonderFlow

-- Equal-weight synthetic populations, one unit per 10,000. Rounded empirical
-- risks as potential-outcome margins. b = positive only under usual care.
structure Pair where
  both : Nat
  b : Nat
  harmed : Nat
  neither : Nat

def fits (x : Pair) (usual trained : Nat) : Prop :=
  x.both + x.b = usual ∧ x.both + x.harmed = trained ∧
  x.both + x.b + x.harmed + x.neither = 10000

theorem constantNet (x : Pair) (h : fits x 1082 767) :
    x.b = 315 + x.harmed ∧ 315 ≤ x.b ∧ x.b ≤ 1082 := by
  unfold fits at h
  omega

-- Compare counts after scaling each population to the actual intervention
-- completer sizes. Keep prevention margins and joint outcomes fixed.
def prev : Pair := ⟨767,315,0,8918⟩
def persistentA : Pair := ⟨3432,1126,0,5442⟩
def persistentB : Pair := ⟨2500,2058,932,4510⟩

theorem ranking :
    fits prev 1082 767 ∧ fits persistentA 4558 3432 ∧
    fits persistentB 4558 3432 ∧
    prev.b * 1474 > persistentA.b * 271 ∧
    prev.b * 1474 < persistentB.b * 271 := by
  unfold fits prev persistentA persistentB
  decide

-- Exact comparison before rounding. Minimum number of recipients needed
-- to account for the entire crude point gap on a one-person-only pathway.
theorem recipients :
    46*767 < 83*1474 - 113*767 ∧ 83*1474 - 113*767 ≤ 47*767 := by decide
end PonderFlow
