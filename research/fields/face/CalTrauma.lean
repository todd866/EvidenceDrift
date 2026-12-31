import Std
namespace CalTrauma
-- Let x be the number of positive assessments in the largest row.
-- Both half-point ties allowed. Four additional sharp cases in the
-- remaining higher rows and 190 or more below the cut are inputs.
theorem sharp (x low : Nat) (rounding : 200*x ≤ 11*2177)
    (floor : 190 ≤ low) :
    1000*(2209*low) > 1000*(1730*(x+4)) + 54*1730*2209 := by
  omega

theorem sharp_total (high low : Nat) (total : high + low = 303)
    (floor : 190 ≤ low) :
    1000*(2209*low) > 1000*(1730*high) + 58*1730*2209 := by
  omega

-- Two permissible blunt totals give opposite signs. The Python
-- enumeration checks that both endpoints can arise from the rows.
example : 84 + 69 = 153 ∧ 91 + 62 = 153 ∧
    2274 * 69 > 1673 * 84 ∧ 2274 * 62 < 1673 * 91 := by decide
end CalTrauma
