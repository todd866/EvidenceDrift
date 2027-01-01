-- Within three-person sessions, centering both variables multiplies
-- their cross product sum by nine relative to ordinary demeaning.
-- Prove the equivalent identity via the sum over three pair differences.
theorem centeredThree (a b c x y z : Int) :
    (2*a-b-c)*(2*x-y-z) + (2*b-a-c)*(2*y-x-z) + (2*c-a-b)*(2*z-x-y) =
    3*((a-b)*(x-y)+(b-c)*(y-z)+(a-c)*(x-z)) := by
  grind

theorem balanceSwitch (sent given : Int) :
    0 < 2 * sent - given ↔ given < 2 * sent := by omega
