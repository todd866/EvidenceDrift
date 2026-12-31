import Std
namespace Kilifi

-- Thousandths for the illustrative mixture. Replacing the first reference
-- with one that carries x/y of the second would preserve the coordinate.
theorem equivalent (x y : Int) :
    (31*y + 969*x = 108*y ↔ 969*x = 77*y) := by omega

-- Compare differences with 1.96 times a candidate standard error in
-- thousandths. At Panga the endpoints straddle the cutoff.
theorem endpoints : 196*9 < 100*77 ∧ 100*77 < 196*49 := by decide

-- Same two proxies held fixed, with upper bounds on difference SEs.
theorem comparison (s t : Int) (hs : s ≤ 43) (ht : t ≤ 44) :
    196*s < 100*(280-108) ∧ 196*t < 100*(371-108) := by omega
end Kilifi
