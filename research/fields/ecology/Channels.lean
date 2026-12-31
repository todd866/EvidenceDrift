import Std
namespace Channels

-- A common bounded change e (millionths) to each score in either direction.
theorem ordered (x y a b e : Int) (lower : a ≤ x) (upper : y ≤ b)
    (margin : 2*e < a-b) : y+e < x-e := by omega

theorem twoMargins : (2: Int)*919 < 1901-61 ∧ 2*223 < 502-55 := by decide

-- Maximum 72 comparisons across 17 rows need only two labels against three.
theorem counts : 9*8 = 72 ∧ 5*4/2 = 10 := by decide
end Channels
