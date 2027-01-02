import Std

-- Magnitudes of f4 and SD in millionths. Magnitude of Z in thousandths.
-- Double the first two scales so that half a last place is one unit.
def aboveRatio (f s z : Nat) : Prop :=
  1000 * (2*f+1) < (z-5) * (2*s-1)
def belowRatio (f s z : Nat) : Prop :=
  (z+5) * (2*s+1) < 1000 * (2*f-1)

theorem finalFour :
    aboveRatio 15792 11075 20220 ∧ aboveRatio 17764 11222 19658 ∧
    aboveRatio 16511 12216 18207 ∧ aboveRatio 13465 13301 18665 := by
  unfold aboveRatio
  decide

theorem villabruna : belowRatio 4202 4553 290 := by
  unfold belowRatio
  decide

def underTwo (f s : Nat) := 2*f + 1 < 2*(2*s-1)
theorem ranges :
    underTwo 15792 11075 ∧ underTwo 17764 11222 ∧
    underTwo 16511 12216 ∧ underTwo 13465 13301 := by
  unfold underTwo
  decide
