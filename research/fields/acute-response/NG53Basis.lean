import Std
namespace NG53Basis
theorem charges :
    124915+450+234*121=153679 ∧ 320054+9000=329054 ∧
    329054-153679=175375 := by decide

-- Counts with zero to three qualifying windows. Moments recovered in Python.
def moments (n s q a b c d : Nat) : Prop :=
  a+b+c+d=n ∧ b+2*c+3*d=s ∧ b+4*c+9*d=q

theorem twoWindows (a b c d e f g h : Nat)
    (i : moments 64 143 359 a b c d) (u : moments 71 115 285 e f g h) :
    50 ≤ c+d ∧ g+h ≤ 47 ∧ 71*(c+d) > 64*(g+h) := by
  unfold moments at *
  omega

-- 0,1,2,3 qualifying periods. Give people with one or two periods
-- either early or late placement, leaving all three-period people fixed.
theorem order :
    moments 64 143 359 4 2 33 25 ∧ moments 71 115 285 22 2 28 19 ∧
    25*71 < (19+28+2)*64 ∧ (25+33+2)*71 > 19*64 := by
  unfold moments
  decide
end NG53Basis
