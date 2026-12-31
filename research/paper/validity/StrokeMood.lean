import Std
namespace StrokeMood

-- If m is the union of depression and fracture on fluoxetine,
-- its maximum is below even the minimum placebo proportion.
theorem two (m p : Nat) (hm : m ≤ 297 + 93) (hp : 396 ≤ p) :
    m * 2951 < p * 2956 := by omega

-- With falls included, consider the physical-event union fixed.
-- x and y are overlaps of depression with this physical union.
def feasible (d a n x : Nat) : Prop :=
  x ≤ d ∧ x ≤ a ∧ d + a ≤ n + x

def lower (x y : Nat) : Prop :=
  (297 + 198 - x) * 2951 < (396 + 139 - y) * 2956

theorem reversal :
    feasible 297 198 2956 20 ∧ feasible 396 139 2951 20 ∧
    feasible 396 139 2951 70 ∧ lower 20 20 ∧ ¬ lower 20 70 ∧
    (297 + 198 - 20) * 2951 > (396 + 139 - 70) * 2956 := by
  unfold feasible lower
  omega

#print axioms two
#print axioms reversal
end StrokeMood
