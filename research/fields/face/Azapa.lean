import Std
namespace Azapa
-- For one terrestrial and one marine reference, the midpoint decides
-- the closer endpoint. Printed units are millionths.
theorem stable_high (x land sea : Nat) (hx : 2*x > 707402+709163)
    (hl : land ≤ 707402) (hs : sea ≤ 709163) :
    land + sea < 2*x := by omega

-- Any nonempty weighting of the four observed comparisons has
-- concordance at least 88 percent. Weights apply per pair in each cell.
theorem lower (a b c d : Nat) :
    88*(60*a+133*b+50*c+19*d) ≤ 100*(60*a+122*b+44*c+19*d) := by omega
end Azapa
