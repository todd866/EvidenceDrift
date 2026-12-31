import Std

-- Yes at baseline, yes at follow-up, and uncertain later.
-- a,b,c,d,e,f stand for YY,YU,Y?,UY,UU,U?.
theorem net (a b c d e f : Nat)
    (pre : a+b+c = 50) (post : a+d = 41) :
    b+c = d+9 := by omega

-- Margins alone do not recover reversals. Both extreme counts attainable.
def margins (a b c d e f : Nat) := (a+b+c,d+e+f,a+d,b+e,c+f)
example : margins 41 9 0 0 14 4 = margins 23 23 4 18 0 0 ∧
    margins 35 12 3 6 11 1 = margins 41 9 0 0 14 4 := by decide

theorem binary_turnover (a b c d e f : Nat)
    (pre : a+b+c = 50) (noPre : d+e+f = 18)
    (post : a+d = 41) : 9 ≤ b+c+d ∧ b+c+d ≤ 45 := by omega

-- The cohort's two "ever" totals require overlap.
theorem both (yesOnly noOnly both neither : Nat)
    (n : yesOnly + noOnly + both + neither = 81)
    (y : yesOnly + both = 65) (u : noOnly + both = 34) :
    18 ≤ both := by omega
