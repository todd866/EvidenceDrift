import Std

namespace FourCodes

-- Twice the credit for pairs across two distinct codes.
-- x and y count the case-control pairs favouring each ordering.
def between (a b x y : Nat) : Nat :=
  if a > b then 2*x else if b > a then 2*y else x+y

theorem ceiling (a b x y : Nat) : between a b x y ≤ 2 * max x y := by
  unfold between
  split
  · omega
  · split <;> omega

-- Liver cases vs ovarian comparators in the female-labelled subset.
-- Codes in (liver, ovarian) order --, -+, +-, ++.
-- Case multiplicities (1,0,9,67), controls (1,15,0,9).
def credit (a b c d : Nat) : Nat :=
  (1*1 + 0*15 + 9*0 + 67*9) +
  between a b (1*15) (0*1) + between a c (1*0) (9*1) +
  between a d (1*9) (67*1) + between b c (0*0) (9*15) +
  between b d (0*9) (67*15) + between c d (9*9) (67*0)

theorem best (a b c d : Nat) : credit a b c d ≤ 3228 := by
  simp only [credit, Nat.reduceMul]
  have h1 := ceiling a b 15 0
  have h2 := ceiling a c 0 9
  have h3 := ceiling a d 9 67
  have h4 := ceiling b c 0 135
  have h5 := ceiling b d 0 1005
  have h6 := ceiling c d 81 0
  omega

theorem attained : credit 1 0 3 2 = 3228 := by decide

end FourCodes
#print axioms FourCodes.best
#print axioms FourCodes.attained
