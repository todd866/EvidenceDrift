-- Conditional arithmetic in years before present. The data are external.
namespace CapeMerger

theorem separation (half merger : Nat)
    (h : 129000 ≤ half) (m : merger ≤ 119513 + 5000) :
    merger + 150 * 29 < half := by omega

-- Replacement shore area can be large despite near-total turnover.
theorem newBand (oldArea retained newArea : Nat)
    (a : 4240 ≤ oldArea) (b : retained ≤ 1) (c : 3419 ≤ newArea) :
    oldArea - retained ≥ 4239 ∧ newArea - retained ≥ 3418 := by omega

end CapeMerger
