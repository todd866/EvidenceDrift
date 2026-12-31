import Std
namespace Pitch

-- Equal weights within each pose. Rounded millionths from pitch.txt.
theorem mixed (tilted level : Int) (_ht : 0 ≤ tilted) (hl : 0 ≤ level)
    (someLevel : 0 < tilted + level) :
    (0 < 5877 * tilted - 2090 * level ↔ 2090 * (tilted + level) < 7967 * tilted) ∧
    -1565 * tilted - 7387 * level < 0 := by omega

theorem equalMix : 0 < (5877 : Int) - 2090 ∧ (-1565 : Int) - 7387 < 0 := by decide
end Pitch
