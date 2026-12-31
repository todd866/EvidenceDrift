import Std
namespace Rims

-- Totals in half-millimetres. Three earlier and four later records.
-- Each reported measurement may differ by at most half a millimetre.
theorem opposed (archEarly archLate cheekEarly cheekLate : Int)
    (a : 2*39 - 3 ≤ archEarly) (b : archLate ≤ 2*32 + 4)
    (c : cheekEarly ≤ 2*72 + 3) (d : 2*109 - 4 ≤ cheekLate) :
    4*archEarly - 3*archLate ≥ 24*4 ∧
    3*cheekLate - 4*cheekEarly ≥ 54 := by omega

-- At least ten of the twelve comparisons must point opposite ways
-- even before inspecting which two pairs tie on the respective measures.
theorem overlap (both archOnly cheekOnly neither : Nat)
    (n : both + archOnly + cheekOnly + neither = 12)
    (a : both + archOnly = 11) (c : both + cheekOnly = 11) :
    both ≥ 10 := by omega
end Rims
