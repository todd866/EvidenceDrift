import Std
namespace Hmcr100

-- The two other escitalopram arms contribute 140 and 144 people.
theorem implied (m : Nat) (h : 562 + 140 + m + 144 = 1120) :
    m = 274 := by omega

-- Cross-products compare escitalopram with duloxetine event odds.
theorem reversal :
    14 * (273 - 20) > 20 * (174 - 14) ∧
    14 * (273 - 20) < 20 * (274 - 14) := by decide

end Hmcr100
