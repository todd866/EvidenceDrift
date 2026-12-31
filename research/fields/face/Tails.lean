import Std
namespace Tails
-- At one bone spring, let a,b,c be signed gaps after the three pure edits.
-- If none engages before d, neither can a mixture. Multiply through
-- by the total weight so integer arithmetic covers rational shares.
theorem mixture (a b c d : Int) (x y z : Nat)
    (ha : d ≤ a) (hb : d ≤ b) (hc : d ≤ c) :
    ((x:Int)+y+z)*d ≤ (x:Int)*a+(y:Int)*b+(z:Int)*c := by
  rw [Int.add_mul, Int.add_mul]
  exact Int.add_le_add (Int.add_le_add
    (Int.mul_le_mul_of_nonneg_left ha (by omega))
    (Int.mul_le_mul_of_nonneg_left hb (by omega)))
    (Int.mul_le_mul_of_nonneg_left hc (by omega))
end Tails
