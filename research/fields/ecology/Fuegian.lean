import Std
namespace Fuegian

-- Both codings reduce to one northern report if the same ambiguous addition
-- changes status in numerator and subtraction.
theorem remainder (extra : Nat) : (4 + extra) - (3 + extra) = 1 := by omega

-- Conditional odds of a report multiply exposure and ascertainment factors
-- in this illustrative model. Either factor alone gives identical weights.
def weight (coefficient i exposure ascertainment : Nat) : Nat :=
  coefficient * (exposure * ascertainment)^i

theorem sameWeights (c i r : Nat) :
    weight c i r 1 = weight c i 1 r := by
  simp [weight]

def choose4 (n : Nat) := n*(n-1)*(n-2)*(n-3)/24

theorem fourAtNorth : 2 * choose4 85 < 100 * choose4 33 ∧
    100 * choose4 33 < 3 * choose4 85 := by decide
end Fuegian
