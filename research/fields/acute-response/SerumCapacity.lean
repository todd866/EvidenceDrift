import Std

namespace SerumCapacity

/-- Each variable counts distinct external keys represented in training,
    grouped by its maximum number of matching development rows.
    free counts training rows outside the molecular screen. -/
theorem training_floor (free linked a b c d e f g : Nat)
    (total : free + linked = 11024)
    (outside : free ≤ 22765 - 20590)
    (capacity : linked ≤ a + 2*b + 3*c + 4*d + 5*e + 6*f + 7*g)
    (h3 : c ≤ 1520) (h4 : d ≤ 602) (h5 : e ≤ 152) (h6 : f ≤ 19) (h7 : g ≤ 2) :
    8849 ≤ linked ∧ 2792 ≤ a + b + c + d + e + f + g := by
  omega

/-- Every lost key requires at least one distinct excluded record. -/
theorem pool_floor (retained lost : Nat)
    (partition : retained + lost = 11799)
    (budget : lost ≤ 22765 - 22033) : 11067 ≤ retained := by
  omega

#print axioms training_floor
#print axioms pool_floor
end SerumCapacity
