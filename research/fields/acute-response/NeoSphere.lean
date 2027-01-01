import Std

namespace NeoSphere

inductive Arm where
  | A | B | C | D
  deriving DecidableEq

structure Contrast where
  test : Arm
  control : Arm
  deriving DecidableEq

-- Both outcomes must use the same ordered pair to form one trial contrast.
structure Effect (pair : Contrast) where
  numerator : Nat
  denominator : Nat
  valid : 0 < denominator

def aligned (pair : Contrast) (_response _survival : Effect pair) : Contrast := pair

def responsePair : Contrast := ⟨.D, .A⟩
def survivalPair : Contrast := ⟨.D, .B⟩

theorem different : responsePair ≠ survivalPair := by decide

-- Counts and sample sizes are supplied externally. Half-up rounding for positives.
def hundredths (x nx y ny : Nat) : Nat := (200*x*ny + nx*y) / (2*nx*y)

theorem printed : hundredths 17 96 23 107 = 82 := by decide
theorem matched : hundredths 17 96 42 107 = 45 := by decide
theorem mismatch : hundredths 17 96 42 107 ≠ 82 := by decide

-- The D/B risk ratio equals (D/A)/(B/A), by cross multiplication.
theorem rebase (d nd a na b nb : Nat) :
    (d*nb) * ((nd*a)*(b*na)) = (nd*b) * ((d*na)*(nb*a)) := by
  ac_rfl

end NeoSphere
