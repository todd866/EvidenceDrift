import Std
namespace Harvest

-- The two success lists are subsets of the same area's successful hunters.
theorem overlap (onlyLand onlySea both other land sea anyCount : Nat)
    (a : land = onlyLand + both) (b : sea = onlySea + both)
    (n : anyCount = onlyLand + onlySea + both + other) :
    land + sea - anyCount ≤ both ∧ both ≤ min land sea := by omega

-- One annual intersection contains each monthly intersection.
theorem combine (annual month actual : Nat) (a : annual ≤ actual)
    (m : month ≤ actual) : max annual month ≤ actual := by omega

theorem floorShare : 2083 * 100 > 60 * 3459 := by decide
end Harvest
