import Std
namespace Ajvide
-- With six child-containing graves, one of three remaining graves
-- has none. Two others have between one and three each.
theorem limits (x y : Nat) (hx : 1 ≤ x ∧ x ≤ 3) (hy : 1 ≤ y ∧ y ≤ 3) :
    24 ≤ 16 + 6 + x + y ∧ 16 + 6 + x + y ≤ 28 := by omega

-- Every observed joint grave can contain kin even if none of
-- the remaining three do. This bounds graves, not pairs.
theorem coverage (rest : Nat) (h : rest ≤ 3) :
    7 < 2 * (4 + rest) ∧ 4 + rest ≤ 7 := by omega

-- More than four fifths of pike laser spots come from three of five teeth.
theorem weighting : 5 * 18 > 4 * (18 + 4) ∧ 5 * 3 < 4 * (3 + 2) := by decide
end Ajvide
