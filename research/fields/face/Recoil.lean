import Std
namespace Recoil

-- Fixed force pattern. A changed reference height subtracts a multiple
-- of total force from torque. This is not a claim about a new trajectory.
theorem axis (h z d f g : Int) :
    (h-d)*f + (z-d)*g = h*f + z*g - d*(f+g) := by
  simp only [Int.sub_mul, Int.mul_add]
  omega

-- At mass ratio 2, the impulse on the unit probe is twice the loss
-- in relative speed divided by three, given these momentum balances.
theorem impulse (start probe head j : Int)
    (probe_balance : start - probe = j) (head_balance : 2*head = j) :
    2*(start - (probe-head)) = 3*j := by omega
end Recoil
