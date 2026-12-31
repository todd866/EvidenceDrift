import Std
namespace Arches
-- Integer weights out of 100. Rounded CT gains in ten-thousandths.
def centre (v : Int) := v*4418 + (100-v)*28867
def arches (v : Int) := v*7655 + (100-v)*9589

-- Allow half a last printed unit per endpoint, hence up to one unit
-- per difference in each layout before weighting.
theorem reversal (v : Int) (hv : 0 ≤ v ∧ v ≤ 100) :
    (v ≤ 85 → arches v + 100 < centre v) ∧
    (86 ≤ v → centre v + 100 < arches v) := by
  unfold arches centre
  omega

theorem equalBudget (a b c budget : Nat) (left : a = b)
    (h : a+b+c = budget) : 2*a+c = budget := by omega
end Arches
