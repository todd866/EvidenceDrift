import Std
namespace Jaco

-- Depths and level falls in centimetres. Uplift is cumulative since
-- deposition. Positive clearance requires d + uplift > fall.
theorem crossing (d : Nat) :
    (7576 < d + 1722 ∧ d + 1558 ≤ 9310) ↔
    (5854 < d ∧ d ≤ 7752) := by omega

-- At 42 ka, a 100 m sill falls short of a 50 m water column under
-- the reference fall, even allowing 0.5 m/ka of uplift.
theorem shallower (d u : Nat) (depth : d ≤ 10000) (uplift : u ≤ 2100) :
    d + u < 7576 + 5000 := by omega

-- A change in the assumed vertical reference shifts every threshold
-- by the same amount at a fixed age.
theorem offset (d u fall shift : Int) :
    d + u > fall + shift ↔ d - shift + u > fall := by omega

theorem alternative : 2400 + 38 * 41 < 4000 ∧ 4000 < 2400 + 42 * 41 := by decide

end Jaco
