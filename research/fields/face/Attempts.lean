import Std
namespace Attempts
-- Integer scale q for rates. Replacing the sum of squared errors across
-- individual attempts by a weighted error on their mean changes the
-- objective only by a term independent of the prediction p.
theorem weighted (n k q p : Int) :
    n * (k * ((q-p)*(q-p)) + (n-k)*(p*p)) =
    (k*q-n*p)*(k*q-n*p) + k*(n-k)*(q*q) := by
  simp only [Int.mul_sub, Int.mul_add,
    Int.mul_comm, Int.mul_left_comm]
  omega
end Attempts
